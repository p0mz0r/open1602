// Not part of the build. Link it with o1602_sim, then: relay_distance PLAYER SAVE...
// Sea distance (straight tiles) between a player's cities, direct and across a third city's Kontors.
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <queue>
#include <vector>

#include "annokit/core/file.hpp"

#include "o1602/assets/building_table.hpp"
#include "o1602/assets/figure_table.hpp"
#include "o1602/assets/game_directory.hpp"
#include "o1602/sim/save_game.hpp"
#include "o1602/sim/sea_paths.hpp"
#include "o1602/sim/ships.hpp"
#include "o1602/sim/world.hpp"
using namespace o1602;
int main(int n, char** v) {
    auto g = assets::GameDirectory::from_environment();
    auto b = assets::BuildingTable::load(*g);
    auto f = assets::FigureTable::load(*g);
    for (int a = 2; a < n; ++a) {
        auto bytes = annokit::core::read_file(v[a]);
        if (!bytes) {
            std::printf("%s: unreadable\n", v[a]);
            continue;
        }
        std::vector<std::string> w;
        auto world = sim::read_game(*bytes, *b, &w, &*f);
        if (!world) {
            std::printf("%s: not read\n", v[a]);
            continue;
        }
        sim::SeaMap sea;
        sea.rebuild(*world, *b);
        const int W = int(sea.width()), H = int(sea.height());
        std::vector<const sim::City*> cs;
        for (const auto& c : world->cities())
            if (int(c.owner) == std::atoi(v[1]))
                cs.push_back(&c);
        std::printf("\n%s: more_kontors %d, cities %zu\n", v[a],
                    int(world->saved_rules() && world->saved_rules()->more_kontors), cs.size());
        const std::size_t N = cs.size();
        // Ports: tiles in reach of a Kontor; "coast": water within 3 tiles of the city's island.
        std::vector<std::vector<int>> port(N), coast(N);
        for (std::size_t i = 0; i < N; ++i) {
            const auto& is = world->island(cs[i]->island);
            const int X = is.header.pos_x, Y = is.header.pos_y, iw = int(is.map.width()), ih = int(is.map.height());
            for (int y = std::max(0, Y - 12); y < std::min(H, Y + ih + 12); ++y)
                for (int x = std::max(0, X - 12); x < std::min(W, X + iw + 12); ++x) {
                    if (!sea.sailable(x, y))
                        continue;
                    if (sim::city_kontor_in_reach(*world, *b, *cs[i], x, y))
                        port[i].push_back(y * W + x);
                    bool near = false;
                    for (int dy = -3; dy <= 3 && !near; ++dy)
                        for (int dx = -3; dx <= 3; ++dx)
                            if (x + dx >= X && x + dx < X + iw && y + dy >= Y && y + dy < Y + ih &&
                                !sea.sailable(x + dx, y + dy)) {
                                near = true;
                                break;
                            }
                    if (near)
                        coast[i].push_back(y * W + x);
                }
            std::printf(
                "  city %u/%u people %u kontors %zu\n", unsigned(cs[i]->island), unsigned(cs[i]->index),
                [&] {
                    unsigned t = 0;
                    for (auto q : cs[i]->inhabitants)
                        t += unsigned(q);
                    return t;
                }(),
                sim::city_kontors(*world, *b, *cs[i]).size());
        }
        const auto search = [&](const std::vector<int>& from) {
            std::vector<float> d(std::size_t(W) * H, 1e9F);
            std::priority_queue<std::pair<float, int>, std::vector<std::pair<float, int>>, std::greater<>> q;
            for (int k : from) {
                d[k] = 0;
                q.push({0, k});
            }
            while (!q.empty()) {
                auto [e, k] = q.top();
                q.pop();
                if (e > d[k])
                    continue;
                for (int dy = -1; dy <= 1; ++dy)
                    for (int dx = -1; dx <= 1; ++dx) {
                        const int x = k % W + dx, y = k / W + dy;
                        if (!sea.sailable(x, y))
                            continue;
                        const float t = e + (dx && dy ? 1.41421F : 1.F);
                        if (t < d[y * W + x]) {
                            d[y * W + x] = t;
                            q.push({t, y * W + x});
                        }
                    }
            }
            return d;
        };
        const auto least = [](const std::vector<float>& d, const std::vector<int>& to) {
            float m = 1e9F;
            for (int k : to)
                m = std::min(m, d[k]);
            return m;
        };
        std::vector<std::vector<float>> D(N, std::vector<float>(N)), C(N, std::vector<float>(N));
        for (std::size_t i = 0; i < N; ++i) {
            auto d = search(port[i]);
            for (std::size_t j = 0; j < N; ++j) {
                D[i][j] = least(d, port[j]);
                C[i][j] = least(d, coast[j]);
            }
        }
        for (std::size_t i = 0; i < N; ++i)
            for (std::size_t j = i + 1; j < N; ++j) {
                float relay = 1e9F, best = 1e9F;
                int rh = -1, bh = -1;
                for (std::size_t h = 0; h < N; ++h)
                    if (h != i && h != j && cs[h]->island != cs[i]->island && cs[h]->island != cs[j]->island) {
                        if (D[i][h] + D[j][h] < relay) {
                            relay = D[i][h] + D[j][h];
                            rh = cs[h]->island;
                        }
                        if (C[i][h] + C[j][h] < best) {
                            best = C[i][h] + C[j][h];
                            bh = cs[h]->island;
                        }
                    }
                std::printf("  %u-%u direct %.0f relay %.0f over %d, with Kontors on every coast %.0f over %d\n",
                            unsigned(cs[i]->island), unsigned(cs[j]->island), D[i][j], relay, rh, best, bh);
            }
    }
}
