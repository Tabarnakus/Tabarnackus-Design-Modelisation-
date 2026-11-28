// Sublevel-set merge tree on a raster, swept in ascending posting height.
#include <algorithm>
#include <cmath>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>
using namespace std;
template <class T>
vector<T> read_data(const char* path, size_t n) {
  ifstream f(path, ios::binary | ios::ate);
  f.seekg(static_cast<streamoff>(f.tellg()) -
          static_cast<streamoff>(n * sizeof(T)));
  vector<T> v(n);
  if (!f.read(reinterpret_cast<char*>(v.data()), n * sizeof(T)))
    throw runtime_error(path);
  return v;
}
struct Pool {
  int seed, first_row, last_row, first_col, last_col, node = -1;
  double area, moment;
  bool significant(double z) const {
    return area > 5 || (z * area - moment) > 50;
  }
};
int main(int argc, char** argv) {
  if (argc != 7) return 2;
  int ny = stoi(argv[3]), nx = stoi(argv[4]), n = nx * ny;
  auto dem = read_data<float>(argv[1], n);
  auto area = read_data<double>(argv[2], ny);
  vector<int> order, parent(n, -1);
  for (int i = 0; i < n; i++)
    if (dem[i] < 0) order.push_back(i);
  sort(order.begin(), order.end(), [&](int a, int b) {
    return dem[a] != dem[b] ? dem[a] < dem[b] : a < b;
  });
  vector<Pool> pools;
  auto find = [&](int a) {
    while (a != parent[a]) {
      parent[a] = parent[parent[a]];
      a = parent[a];
    }
    return a;
  };
  // Pool statistics are indexed only by active representatives.
  vector<int> slot(n, -1), free_slots;
  int next = 0;
  ofstream out(argv[5]);
  out << setprecision(14) << "id,parent,seed,spill,z,A,V,r0,r1,c0,c1\n";
  auto emit = [&](Pool& p, int up, int i, double z) {
    if (p.node < 0) p.node = next++;
    out << p.node << ',' << up << ',' << p.seed << ',' << i << ',' << z << ','
        << p.area << ',' << (p.area * z - p.moment) / 1000 << ',' << p.first_row
        << ',' << p.last_row << ',' << p.first_col << ',' << p.last_col << '\n';
  };
  for (int i : order) {
    int r = i / nx, c = i % nx, root = i;
    double z = dem[i];
    parent[i] = i;
    Pool p = {i, r, r, c, c, -1, area[r], area[r] * z};
    int neighbours[] = {c ? i - 1 : -1, c + 1 < nx ? i + 1 : -1,
                        r ? i - nx : -1, r + 1 < ny ? i + nx : -1};
    for (int j : neighbours) {
      if (j < 0 || parent[j] < 0) continue;
      int b = find(j);
      if (b == root) continue;
      Pool q = pools[slot[b]];
      free_slots.push_back(slot[b]);
      if (p.significant(z) && q.significant(z)) {
        int up = next++;
        emit(p, up, i, z);
        emit(q, up, i, z);
        p.node = up;
      } else if (q.node >= 0)
        p.node = q.node;
      if (dem[q.seed] < dem[p.seed] ||
          (dem[q.seed] == dem[p.seed] && q.seed < p.seed))
        p.seed = q.seed;
      p.first_row = min(p.first_row, q.first_row);
      p.last_row = max(p.last_row, q.last_row);
      p.first_col = min(p.first_col, q.first_col);
      p.last_col = max(p.last_col, q.last_col);
      p.area += q.area;
      p.moment += q.moment;
      parent[b] = root;
    }
    if (free_slots.empty()) {
      slot[root] = pools.size();
      pools.push_back(p);
    } else {
      slot[root] = free_slots.back();
      free_slots.pop_back();
      pools[slot[root]] = p;
    }
  }
  int seed = order.front();
  auto p = pools[slot[find(seed)]];
  emit(p, -1, -1, 0);
  ofstream meta(argv[6]);
  meta << p.node;
}
