// SPDX-License-Identifier: GPL-3.0-or-later
//
// Improved computers spend their gold from one budget (ai_overview.hpp): a plan that costs gold
// is made only while the gold, less what plans under way set aside, stays above a cushion now,
// when the plan begins to pay and at the horizon. The computer reckons with what it sees in its
// own statistics windows, nothing else.
#include <algorithm>
#include <array>

#include "ai_engine.hpp"
#include "ai_tables.hpp"
#include "ai_view.hpp"

#include "o1602/sim/consumption.hpp"
#include "o1602/sim/goods_statistics.hpp"

namespace o1602::sim::ai {

std::int64_t Budget::cushion() const noexcept {
    return std::int64_t{cushion_minutes} * std::max<std::int64_t>(0, outflow - reliable);
}

std::int64_t Budget::at(const Commitment& c, std::uint32_t minute) const noexcept {
    const std::int64_t m = minute;
    const std::int64_t paying = std::max<std::int64_t>(0, m - std::int64_t{c.delay});
    return cash - reserved - c.cost + m * (net - c.upkeep) + paying * c.value;
}

Refusal Budget::refusal(const Commitment& c) const noexcept {
    const std::int64_t keep = cushion();
    if (at(c, 0) < keep) {
        return Refusal::Now;
    }
    if (at(c, std::min(c.delay, horizon)) < keep) {
        return Refusal::Delivery;
    }
    return at(c, horizon) < keep ? Refusal::Horizon : Refusal::None;
}

bool Budget::allows(const Commitment& c) const noexcept {
    return refusal(c) == Refusal::None;
}

std::uint32_t growth_batch(const Budget& budget, const Commitment& plan) noexcept {
    const std::int64_t spare = budget.at(plan, 0) - budget.cushion();
    const std::int64_t income = budget.net - plan.upkeep;
    if (spare < 1000 || income <= 0 || !budget.allows(plan)) {
        return 0;
    }
    if (spare >= 8000 && income >= kGrowIncome) {
        return 12;
    }
    return spare >= 3000 && income >= kGrowIncome / 2 ? 8 : 4;
}

std::uint32_t frontier_markets(const Budget& budget, const Commitment& plan, std::uint32_t land, std::uint32_t houses,
                               std::uint32_t farms) noexcept {
    // Keep a working float after the road, market and next building. A field producer takes
    // roughly four houses' room. Even a wealthy player must fill out the existing districts.
    const std::uint32_t batch = growth_batch(budget, plan);
    if (land < kGrowFrom || batch == 0) {
        return 0;
    }
    // A one/two/three-block batch corresponds to four/three/two blocks per market.
    const std::uint32_t density = 20 - batch;
    // Overlapping market circles may cover the whole island; demand and cash gate the rest.
    return std::min(land / (kGrowLand / 4), (houses + 4U * farms) / density);
}

const std::vector<std::int32_t>& Engine::city_costs() const {
    // All players share one scan until the next command or tick. Outside tick() the world
    // can change between queries without going through execute().
    if (!m_in_tick || !rivals() || m_city_costs.empty()) {
        m_city_costs = running_costs(m_world, m_buildings);
    }
    return m_city_costs;
}

Budget Engine::gold_budget(const AiPlayer& p) const {
    const Balance& bal = m_world.balance();
    Budget b;
    b.cash = player(p).money;
    b.reserved = reserved(p);
    b.horizon = bal.ai_budget_horizon_minutes;
    b.cushion_minutes = bal.ai_budget_cushion_minutes;
    // The flows change with the minutes, not with each plan of a step: worked out once a step.
    if (m_budgets.size() <= p.player) {
        m_budgets.resize(std::size_t{p.player} + 1);
    }
    BudgetCache& cache = m_budgets[p.player];
    if (!cache.valid || cache.ms != now_ms()) {
        cache.valid = true;
        cache.ms = now_ms();
        cache.net = earned_income(p);
        cache.outflow = outflow(p);
        cache.reliable = reliable_income(p);
        // A young colony's expected costs stay in the projection until its statistics show them.
        const std::int64_t young = young_colonies_gap(p);
        cache.net -= young;
        cache.outflow += young;
    }
    b.net = cache.net;
    b.outflow = cache.outflow;
    b.reliable = cache.reliable;
    return b;
}

std::int64_t Engine::outflow(const AiPlayer& p) const {
    // What the computer pays out a minute without the trade it could do without: the running costs
    // of its cities, its army's upkeep and the inhabitants' goods it bought, a minute over the
    // horizon's last minutes (the tab "Handel").
    std::int64_t sum = military_cost(p);
    const auto& costs = city_costs();
    for (std::size_t i = 0; i < m_world.cities().size(); ++i) {
        if (m_world.cities()[i].owner == p.player) {
            sum += costs[i];
        }
    }
    std::array<bool, 256> eaten{};
    eaten[m_buildings.food_ware()] = true;
    for (const assets::ResidentClass& k : m_buildings.resident_classes()) {
        for (const assets::ResidentClass::Need& n : k.needs) {
            eaten[n.ware] = true;
        }
    }
    const GoodsScope scope{p.player, std::nullopt};
    for (std::size_t w = 0; w < eaten.size(); ++w) {
        if (eaten[w]) {
            const FlowTotals t =
                goods_totals(m_world, scope, static_cast<std::uint8_t>(w), m_world.balance().ai_budget_horizon_minutes);
            if (t.minutes != 0) {
                sum += static_cast<std::int64_t>(t.of(GoodsFlow::BoughtValue) / t.minutes);
            }
        }
    }
    return sum;
}

std::int64_t Engine::reliable_income(const AiPlayer& p) const {
    // The taxes a computer can count on: those of its cities whose inhabitants have their food. A
    // growing city whose taxes pay its outflow keeps no cushion; one whose taxes would fall with a
    // famine keeps what the outflow takes beyond the rest.
    std::int64_t sum = 0;
    for (const City& c : m_world.cities()) {
        if (c.owner == p.player && population(c) > 0 && !food_short(c)) {
            sum += tax_income(c, m_buildings);
        }
    }
    return sum;
}

std::int64_t Engine::class_taxes(const City& city, std::size_t k, std::uint64_t people) const {
    return m_sheet.tax(k, people, k < city.tax_rate.size() ? city.tax_rate[k] : kFullSupply);
}

bool Engine::young_colony(const City& c) const {
    // A city whose statistics do not yet cover the horizon: its build-out and supply still come.
    return c.ledger.minutes_closed() < m_world.balance().ai_budget_horizon_minutes;
}

std::int64_t Engine::young_colonies_gap(const AiPlayer& p) const {
    // What the young colonies will cost a minute beyond what they cost now: the upkeep their
    // founding was weighed with (colony_commitment, from the grown colonies) less their deficit
    // now. Without it the budget saw a fresh colony at its Kontor's running costs and founded the
    // next one minutes later; five within 80 minutes took a computer into debt.
    if (!rivals() || p.pirates) {
        return 0;
    }
    std::int64_t expected = colony_deficit(p);
    if (const assets::BuildingType* b = by_id(id::kontor(1)); b != nullptr) {
        expected = std::max<std::int64_t>(expected, b->running_cost);
    }
    const auto& costs = city_costs();
    std::int64_t gap = 0;
    for (std::size_t i = 0; i < m_world.cities().size(); ++i) {
        const City& c = m_world.cities()[i];
        if (c.owner != p.player || is_home(p, c) || !young_colony(c)) {
            continue;
        }
        const std::int64_t now = std::int64_t{costs[i]} - tax_income(c, m_buildings);
        gap += std::max<std::int64_t>(0, expected - now);
    }
    return gap;
}

std::int64_t Engine::reserved(const AiPlayer& p) const {
    // A founding under way keeps the colony's gold until its Kontor stands (colony_savings): the
    // ship that is called home to load or sails with the load.
    if (!rivals() || p.pirates) {
        return 0;
    }
    // G4b: and from when the colony is planned (colony_plan); the aggressor's room colony while it
    // saves for it (room_saving).
    return p.settle.active || p.settle.ship != 0 || p.settle.plan_crop != 0 || room_saving(p)
               ? std::int64_t{colony_money(p)}
               : 0;
}

std::int64_t Engine::planned_colony_gold(const AiPlayer& p) const {
    // As colony_plan weighs its candidates: the plan's gold is the colony's own, so is the gold the
    // aggressor saves for its room colony.
    return rivals() && !p.pirates && (p.settle.plan_crop != 0 || room_saving(p)) ? std::int64_t{colony_money(p)} : 0;
}

Budget Engine::spend_budget(const AiPlayer& p, Spend what, std::int64_t own) const {
    Budget b = gold_budget(p);
    b.reserved -= own;
    // Open1602: the aggressor founds its colonies on a thinner cushion; the gold still has to
    // last now, at the delivery and at the horizon.
    if (aggressor(p) && (what == Spend::Colony || what == Spend::RoomColony || what == Spend::GoalColony)) {
        b.cushion_minutes /= kAggressorCushionDivisor;
    }
    return b;
}

bool Engine::can_commit(const AiPlayer& p, const Commitment& c, Spend what, std::int64_t own) const {
    const Budget b = spend_budget(p, what, own);
    const Refusal r = b.refusal(c);
    if (r != Refusal::None && logging()) {
        // Logged once a game minute per kind of plan, to measure which check refuses what.
        static constexpr std::array<const char*, kSpends> kWhat{
            "building", "ship", "colony", "room colony", "goal colony", "unit", "tower", "war", "army"};
        static constexpr std::array<const char*, 4> kWhy{"", "now", "delivery", "horizon"};
        if (m_refusals_logged.size() <= p.player) {
            m_refusals_logged.resize(std::size_t{p.player} + 1);
        }
        std::uint64_t& last = m_refusals_logged[p.player][static_cast<std::size_t>(what)];
        const std::uint64_t minute = now_ms() / 60'000 + 1;
        if (last != minute) {
            last = minute;
            log(p,
                "budget refuses %s (%s): cash %lld reserved %lld cost %lld upkeep %lld value %lld net %lld "
                "cushion %lld war %d at0 %lld atD %lld atH %lld",
                kWhat[static_cast<std::size_t>(what)], kWhy[static_cast<std::size_t>(r)],
                static_cast<long long>(b.cash), static_cast<long long>(b.reserved), static_cast<long long>(c.cost),
                static_cast<long long>(c.upkeep), static_cast<long long>(c.value), static_cast<long long>(b.net),
                static_cast<long long>(b.cushion()), 0, static_cast<long long>(b.at(c, 0)),
                static_cast<long long>(b.at(c, std::min(c.delay, b.horizon))),
                static_cast<long long>(b.at(c, b.horizon)));
        }
    }
    return r == Refusal::None;
}

std::int64_t Engine::price_paid(const AiPlayer& p, std::uint8_t w, std::uint64_t amount) const {
    // What `amount` (1/32 t) of the good costs bought: at the price its cities paid over the
    // horizon, else at the price every Kontor starts with.
    const FlowTotals t =
        goods_totals(m_world, GoodsScope{p.player, std::nullopt}, w, m_world.balance().ai_budget_horizon_minutes);
    if (const std::uint64_t bought = t.of(GoodsFlow::Bought); bought != 0) {
        return static_cast<std::int64_t>(amount * t.of(GoodsFlow::BoughtValue) / bought);
    }
    return static_cast<std::int64_t>(amount * base_price(w) / kTon);
}

std::int64_t Engine::gate_value(const AiPlayer& p, std::uint8_t good) const {
    // What the home city gains a minute once it has `good`, which its cities make too little of: the
    // taxes of half the class below each class that asks for it beyond the class below (as
    // ascent_extra counts the rise), less what those risen inhabitants' other new goods cost bought
    // where the computer's cities do not make them.
    if (!p.home_valid || good == 0 || goods_ahead(p.player, good) == 0) {
        return 0;
    }
    const City* home = city(p.home_island, p.home_city);
    if (home == nullptr || home->owner != p.player) {
        return 0;
    }
    const auto& classes = m_buildings.resident_classes();
    const auto taxes = [&](std::size_t k, std::uint64_t people) -> std::int64_t {
        return class_taxes(*home, k, people);
    };
    std::int64_t value = 0;
    for (std::size_t k = 1; k < classes.size() && k - 1 < home->inhabitants.size(); ++k) {
        if (ascent_extra(*home, k, good) == 0) {
            continue;
        }
        const std::uint64_t risers = home->inhabitants[k - 1] / 2;
        value += taxes(k, risers) - taxes(k - 1, risers);
        for (const assets::ResidentClass::Need& n : classes[k].needs) {
            if (n.ware == good) {
                continue;
            }
            const std::uint32_t more = ascent_extra(*home, k, n.ware);
            const std::uint32_t bought = std::min(more, goods_ahead(p.player, n.ware));
            value -= price_paid(p, n.ware, bought);
        }
    }
    return value;
}

std::int64_t Engine::tax_gain(const AiPlayer& p, std::uint8_t good, bool lasting) const {
    // A player's reason for early alcohol (docs/industrialist/human-games.md, seed 20): settlers with
    // it pay 45 % instead of 33 %, which carries the plantation and keeps the balance above zero.
    if (!rivals() || p.pirates || p.strategy.character != character::kIndustrialist || !p.home_valid || good == 0) {
        return 0;
    }
    const City* home = city(p.home_island, p.home_city);
    if (home == nullptr || home->owner != p.player || good >= home->supply.size()) {
        return 0;
    }
    const auto& classes = m_buildings.resident_classes();
    // A good only bought lasts as long as others have it to spare.
    const bool bought = lasting && std::ranges::none_of(m_world.cities(), [&](const City& o) {
                            return o.owner == p.player && supply(o, good) != 0;
                        });
    std::int64_t gain = 0;
    for (std::size_t k = 0; k < classes.size() && k < home->inhabitants.size(); ++k) {
        if (std::ranges::any_of(classes[k].needs, [&](const auto& n) { return n.ware == good; })) {
            gain += m_sheet.tax(k, home->inhabitants[k], chosen_tax(*home, k, false, 0, good)) -
                    m_sheet.tax(k, home->inhabitants[k],
                                chosen_tax(*home, k, false, 0, 0, bought ? good : std::uint8_t{0}));
        }
    }
    return gain;
}

std::int64_t Engine::rise_gain(const AiPlayer& p, const City& c) const {
    constexpr std::size_t kCitizenClass = 2;
    const auto& classes = m_buildings.resident_classes();
    if (classes.size() <= kCitizenClass || c.inhabitants.size() < kCitizenClass) {
        return 0;
    }
    // Their houses take more people as citizens, which is most of the gain.
    const std::uint64_t risers = c.inhabitants[kCitizenClass - 1] / 2;
    const std::uint64_t citizens = risers * m_sheet.max_per_house(kCitizenClass) /
                                   std::max<std::uint64_t>(1, m_sheet.max_per_house(kCitizenClass - 1));
    std::int64_t gain = m_sheet.tax(kCitizenClass, citizens, chosen_tax(c, kCitizenClass, false, 0)) -
                        class_taxes(c, kCitizenClass - 1, risers);
    for (const assets::ResidentClass::Need& n : classes[kCitizenClass].needs) {
        // What its cities do not make of the good, bought.
        std::uint64_t used = Sheet::per_minute(citizens * m_sheet.need_amount(kCitizenClass, n.ware));
        std::uint64_t made = Sheet::per_minute(risers * m_sheet.need_amount(kCitizenClass - 1, n.ware));
        const std::uint64_t more = used - std::min(used, made);
        used = more;
        made = 0;
        for (const City& o : m_world.cities()) {
            if (o.owner == p.player) {
                used += demand(o, n.ware);
                made += supply(o, n.ware);
            }
        }
        gain -= price_paid(p, n.ware, std::min(more, used - std::min(used, made)));
    }
    return gain;
}

bool Engine::gain_carries(std::int64_t gain, std::int64_t upkeep, std::int64_t net) noexcept {
    return gain > upkeep && net + gain - upkeep > 0;
}

namespace {

/// The good a colony's crop is grown for, 0 for one that opens no class (ore, gold, cotton).
// shortcut: the original's fixed crop and ware ids; upgrade (PM) to the table's chain from the crop's
// field to a class's need when mods add crops, which P2.8's colony value then follows.
std::uint8_t crop_good(std::uint8_t crop) {
    switch (crop) {
        case ware::kWineField:
        case ware::kSugarField:
            return ware::kAlcohol;
        case ware::kTobaccoField:
            return ware::kTobaccoGoods;
        case ware::kSpiceField:
            return ware::kSpices;
        case ware::kCocoaField:
            return ware::kCocoa;
        default:
            return 0;
    }
}

}  // namespace

std::optional<Commitment> Engine::first_chain(const AiPlayer& p, std::uint8_t crop, std::uint32_t fields,
                                              std::uint32_t shops) const {
    const std::vector<std::pair<const assets::BuildingType*, std::uint32_t>> parts = colony_chain(p, crop).parts;
    if (parts.empty() || std::ranges::any_of(parts, [](const auto& part) { return part.first == nullptr; })) {
        return std::nullopt;
    }
    Commitment c;
    const auto add = [&](const assets::BuildingType& b, std::uint32_t wanted, std::uint32_t built) {
        const std::int64_t missing = wanted - std::min(wanted, built);
        c.cost += missing * b.build_cost.money;
        c.upkeep += missing * b.running_cost;
    };
    add(*parts.front().first, static_cast<std::uint32_t>(parts.size()), fields);
    if (parts.size() > 1) {
        add(*parts.back().first, 1, shops);
    }
    return c;
}

bool Engine::early_colony(const AiPlayer& p) const {
    return rivals() && !p.pirates && p.strategy.character == character::kIndustrialist && p.cities == 1 &&
           player(p).money < colony_money(p, 0);
}

std::optional<Commitment> Engine::gain_colony(const AiPlayer& p, std::uint8_t crop) const {
    // The usual colony waits for 3,000 gold, which a home city that cannot grow the crop held only at
    // minute 270 to 310 (seed 20); the player started one with 80 to 700.
    const std::uint8_t good = crop_good(crop);
    if (p.cities != 1 || good == 0) {
        return std::nullopt;
    }
    const std::int64_t gain = tax_gain(p, good, true);
    if (gain <= 0 || std::ranges::any_of(luxury_crops(p), [&](const LuxuryCrop& l) {
            return l.good == good && view(p).grows(p.home_island, l.field);
        })) {
        return std::nullopt;
    }
    std::optional<Commitment> c = first_chain(p, crop, 0, 0);
    if (!c) {
        return std::nullopt;
    }
    if (const assets::BuildingType* b = by_id(id::kontor(1)); b != nullptr) {
        c->cost += b->build_cost.money;
        c->upkeep += b->running_cost;
    }
    // The balance now has the taxes of the bought good already.
    if (!gain_carries(gain, c->upkeep, earned_income(p) - (gain - tax_gain(p, good)))) {
        return std::nullopt;
    }
    c->value = gain;
    if (crop == p.settle.plan_crop) {
        // The plan was made with an island for it. Asked again here, the search for the island weighs
        // the goal's colony, that the gold set aside for the plan, and that this colony without end.
        return c;
    }
    const std::size_t islands = m_world.islands().size();  // ai-view: Regel: the islands on the map
    for (std::size_t i = 0; i < islands; ++i) {
        const auto island = static_cast<std::uint16_t>(i);
        if (island != p.home_island && island_allowed(p, island) &&
            colony_island_open(p, island, crop, kColonyFloor, false, true)) {
            return c;
        }
    }
    return std::nullopt;
}

bool Engine::home_short_of_crop(const AiPlayer& p, std::uint8_t crop) const {
    const City* home = p.home_valid ? city(p.home_island, p.home_city) : nullptr;
    const std::uint8_t good = crop_good(crop);
    return home != nullptr && good != 0 && demand(*home, good) > supply(*home, good);
}

bool Engine::home_wants_crop(const AiPlayer& p, std::uint8_t crop) const {
    const City* home = p.home_valid ? city(p.home_island, p.home_city) : nullptr;
    const std::uint8_t good = crop_good(crop);
    return home != nullptr && good != 0 && demand_ahead(*home, good) > supply(*home, good);
}

Inflow Engine::colony_inflow(const City& home, std::uint8_t crop, const Commitment& c) const {
    // shortcut: the colony covers what the home city lacks of the good, from the interim delivery
    // minute on; upgrade when P2.8 projects the colony's own crop and the ships' runs.
    Inflow in;
    in.ware = crop_good(crop);
    in.from = c.delay + 1;
    in.until = m_world.balance().ai_budget_horizon_minutes;
    const FlowTotals t = home.ledger.totals(in.ware, in.until);
    if (in.ware != 0 && t.minutes != 0 && t.of(GoodsFlow::Demand) > t.of(GoodsFlow::Residents)) {
        in.per_minute = static_cast<std::int64_t>((t.of(GoodsFlow::Demand) - t.of(GoodsFlow::Residents)) / t.minutes);
    }
    return in;
}

ColonyBundle colony_bundle(const Sheet& sheet, const Inflow& good, std::uint64_t made, Commitment& c) {
    ColonyBundle out;
    out.inflow = good;
    // The workshop of the table that makes the good from one raw material (P2.7c's single input),
    // a raw material that a staffed producer makes: a plantation's field ware employs nobody, and a
    // plantation is the colony's, not a workshop at home.
    const auto staffed = [&](std::uint8_t w) {
        return std::ranges::any_of(sheet.producers(),
                                   [w](const Sheet::Producer& r) { return r.ware == w && r.workers != 0; });
    };
    const Sheet::Producer* shop = nullptr;
    for (const Sheet::Producer& r : sheet.producers()) {
        if (r.ware == good.ware && r.raw != 0 && r.raw2 == 0 && r.output != 0 && staffed(r.raw)) {
            shop = &r;
            break;
        }
    }
    if (shop == nullptr) {
        return out;  // the crop's good comes from the field itself
    }
    out.inflow.ware = shop->raw;
    out.inflow.per_minute =
        good.per_minute * static_cast<std::int64_t>(shop->raw_use) / static_cast<std::int64_t>(shop->output);
    if (made == 0) {
        out.workshop = shop;
        c.cost += shop->build_cost.money;
        c.upkeep += shop->running_cost;
    }
    return out;
}

ColonyUpkeep colony_upkeep(const Sheet& sheet, const ColonyBundle& b, std::int64_t kontor, std::uint32_t rate) {
    ColonyUpkeep u;
    // The colony's plantations for the inflow: the table's producer of that ware with workers (a
    // plantation harvests its field ware; the fields themselves employ nobody).
    // shortcut: the field's cycle alone, its walks left out (Sheet::Producer::output), and the
    // workers' houses at no running cost and from the founding, the workshop from when its raw
    // material comes in; upgrade when P2.8 projects the colony's own build-out.
    std::int64_t fields_cost = 0;
    for (const Sheet::Producer& r : sheet.producers()) {
        if (r.ware == b.inflow.ware && r.raw2 == 0 && r.output != 0 && r.workers != 0) {
            const auto need = static_cast<std::uint64_t>(std::max<std::int64_t>(b.inflow.per_minute, 0));
            u.fields = static_cast<std::uint32_t>(std::max<std::uint64_t>((need + r.output - 1) / r.output, 1));
            u.workers = std::uint64_t{u.fields} * r.workers;
            fields_cost = std::int64_t{u.fields} * r.running_cost;
            break;
        }
    }
    u.colony = kontor + fields_cost - sheet.tax(0, u.workers, rate);
    if (b.workshop != nullptr) {
        u.workshop = b.workshop->running_cost;
        u.workshop_from = b.inflow.from;
    }
    return u;
}

Patience patience(std::int64_t gold, std::int64_t cost, std::int64_t home_gold, std::int64_t home_cost) noexcept {
    if (gold <= 0) {
        return Patience::NotPositive;
    }
    // gold / cost at or below home_gold / home_cost; a home build that does not pay sets no bar.
    if (home_cost > 0 && home_gold > 0 && gold * home_cost <= home_gold * cost) {
        return Patience::HomeRate;
    }
    return Patience::Pays;
}

const char* patience_name(Patience v) noexcept {
    switch (v) {
        case Patience::Pays:
            return "pays";
        case Patience::NotPositive:
            return "refused: not positive";
        case Patience::HomeRate:
            return "refused: home rate";
    }
    return "";
}

ActionValue with_upkeep(ActionValue v, std::int64_t booked, const ColonyUpkeep& u) {
    std::int64_t diff = 0;
    v.payback = 0;
    for (std::size_t m = 1; m < v.gold.size(); ++m) {
        const std::int64_t colony = u.by_minute.empty() ? u.colony : u.by_minute[std::min(m, u.by_minute.size()) - 1];
        diff += booked - colony - (u.workshop_from != 0 && m >= u.workshop_from ? u.workshop : 0);
        v.gold[m] += diff;
        if (v.payback == 0 && v.gold[m] > 0) {
            v.payback = static_cast<std::uint32_t>(m);
        }
    }
    return v;
}

ColonyBundle Engine::colony_bundle(const City& home, std::uint8_t crop, Commitment& c) const {
    const Inflow good = colony_inflow(home, crop, c);
    // shortcut: "makes none" from the home ledger's production of the good over the horizon; upgrade
    // when a workshop that has not yet made anything counts.
    const FlowTotals t = home.ledger.totals(good.ware, m_world.balance().ai_budget_horizon_minutes);
    return ai::colony_bundle(m_sheet, good, t.of(GoodsFlow::Produced), c);
}

Commitment Engine::colony_commitment(const AiPlayer& p, std::uint8_t crop) const {
    // A colony costs its gold now and, a minute, what one of the computer's colonies costs beyond
    // its taxes (at least its Kontor's running costs); it brings what its crop's good opens in the
    // home city (gate_value), once it delivers, half the horizon from now.
    Commitment c;
    const std::optional<Commitment> small = gain_colony(p, crop);
    c.cost = colony_money(p, crop);
    std::int64_t kontor = 0;
    if (const assets::BuildingType* b = by_id(id::kontor(1)); b != nullptr) {
        kontor = b->running_cost;
    }
    c.upkeep = std::max(colony_deficit(p), kontor);
    c.value = gate_value(p, crop_good(crop));
    // Interim: half the horizon. When a colony delivers follows from its Kontor's and fields' build
    // time, the crop's cycle and the sail home, which are not known before the island is chosen.
    c.delay = m_world.balance().ai_budget_horizon_minutes / 2;
    if (small) {
        c.upkeep = small->upkeep;
        c.delay = std::min(c.delay, kGainDelay);  // its upkeep, too, starts only with its buildings
        c.value += small->value;
    }
    return c;
}

}  // namespace o1602::sim::ai
