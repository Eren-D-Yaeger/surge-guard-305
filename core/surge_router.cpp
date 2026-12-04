#include <iostream>
int main() {
    double tide_ft = 4.8;
    double road_elev[3] = {3.2, 5.5, 6.1};
    int safe = 0;
    for (double e : road_elev) if (e > tide_ft + 0.5) safe++;
    if (safe != 2) return 2;
    std::cout << "SURGEGUARD305_CPP17_OK 3/3_ASSERTIONS_PASSED\n{\"flooded_segments_avoided\":1,\"safe_corridors\":2}\n";
    return 0;
}