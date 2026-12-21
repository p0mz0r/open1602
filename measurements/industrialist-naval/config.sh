# Naval measurement of industrialist step 6 (defense fixes + fleet tasking).
# Exes are frozen copies in build/naval; hashes.sha256 has them, the base and the start saves.
BEFORE_SHA=61deed9d   # p0mz0r/industrialist before step 6
AFTER_SHA=9151f797    # p0mz0r/industrialist with step 6 merged
# ctl: 61deed9d merged with ae22e630 (bounded search steps, af1656b6 brings it between the two
# commits above). ctl vs 9151f797 is step 6 alone; 61deed9d vs 9151f797 also has the search steps.
# FIX_SHA: p0mz0r/industrialist-fleet-fixes (fleet defense fixes, the rest of step 6), run against ctl.
FIX_SHA=fd8434a6
# Round 2: WARLOG_SHA = FIX_SHA + the attack-war log line (same games); HOLD_SHA adds the hold at the
# Kontor; HOLD_SHA"noeq" is HOLD_SHA built with the equal-strength rule off (a local build, not a
# commit); FINAL_SHA = HOLD_SHA + the sink log line (same games as HOLD_SHA).
WARLOG_SHA=b26c6869
HOLD_SHA=19fe7908
FINAL_SHA=c6cf584b
# Ship safety (p0mz0r/ship-safety): SAFE_BASE = the previous final, frozen from 874c39c1 (same games
# as FINAL_SHA); SAFE1 = the danger rule only; SAFE_SHA = both fixes plus the wait log line.
SAFE_BASE=874c39c1
SAFE1=f4879e80
SAFE_SHA=7881ad75
# Trade carts (p0mz0r/cart-safety): CART_BASE = p0mz0r/industrialist HEAD, CART_SHA = the cart hold.
# Run with ARMS="$CART_BASE $CART_SHA" and cases s11:210 g11:245 only; carts.py makes carts.jsonl.
CART_BASE=beed8263
CART_SHA=714cf31c
# Round 2 (road check): CART2_BASE = 714cf31c with the tons in the fetch line (log only, same games),
# CART2_SHA = the final commit; CART_HOLD0 = 7ca23668 built with kCartHold = 0 (calibration only).
# Case c3: the beed8263 g11 game at 18900 s (o1602-tool-beed8263 bench start/g11.o1602 --minutes 70
# --out start/c3.o1602), start minute 0. Run with ONLY="s11:210 g11:245 c3:0".
CART2_BASE=714log
CART2_SHA=116a9e11
ARMS=${ARMS:-"$BEFORE_SHA ctl $AFTER_SHA $FIX_SHA $WARLOG_SHA $HOLD_SHA ${HOLD_SHA}noeq $FINAL_SHA $SAFE_BASE $SAFE1 e5980c58 $SAFE_SHA"}
# Base saves, made with the after exe (all three are 6-player own worlds, 612x429, level 3):
#   s11/s5: o1602-tool bench --players 6 --level 3 --seed 11|5 --minutes 5 --out sN.o1602
#           (natural characters: s11 has a conqueror and an aggressor, s5 likewise)
#   g11:    o1602-tool aggressor s11.o1602 g11.o1602   (every computer an aggressor)
# case:start minute, a few minutes before the first war in a 400-minute scout run of the after exe.
CASES="s11:210 s5:225 g11:245"
SEGMENT=10      # minutes per bench call; ships are counted between calls
SEGMENTS=15     # 150 minutes from the start save
