On the first sheet I can stop 5 squares east with A. All the east or west moves change the east coordinate by 5, so I can't do better.

On the second sheet I get 25 east by b A b A b A b. My heights are 0, -3, 1, -2, 2, -1, 3, 0. Each A adds 3 east and 4 north, and each b adds 4 east and takes away 3 north. For any journey let m be the net number of A moves and n the net number of B moves. To end at height zero I need 4m + 3n = 0. That makes m a multiple of 3 and n the opposite multiple of 4. The east coordinate is then a multiple of 3·3 + 4·4 = 25. With just two rows each side I can't even take my first step since every arrow changes the height by at least 3.

For example, use the letters A B A b A on both sheets. The displacement from visit 2 to visit 5 is two A and one b. On the first sheet that is (10,-5), on the second (10,5). Both have squared distance 125. In general the two arrows in each drawing are perpendicular and have length 5, so if the net letters between any two visits are p A and q B, the squared distance is 25(p²+q²) on either sheet. The friend could keep the direction of the east grid line relative to an arrow, or the coordinates of the first visit after A, to tell the sheets apart.

I used the divisibility rule for 3 and 4 and the Pythagorean theorem, which the page doesn't supply. I also assumed visits are the stops at the ends of full arrows, and compared the same letter sequence on both sheets.

Prediction to test: with three rows above and below, the seven letters b A b A b A b end exactly 25 squares east on the second sheet; every intermediate visit stays inside the strip.
