// Four-neighbour minimax flood. A FIFO handles cells below the active sill.
#include <algorithm>
#include <cmath>
#include <deque>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <queue>
#include <stdexcept>
#include <vector>
using namespace std;
template <class T>
vector<T> read_data(const char* path, size_t count) {
  ifstream f(path, ios::binary | ios::ate);
  f.seekg(static_cast<streamoff>(f.tellg()) -
          static_cast<streamoff>(count * sizeof(T)));
  vector<T> v(count);
  if (!f.read(reinterpret_cast<char*>(v.data()), count * sizeof(T)))
    throw runtime_error(path);
  return v;
}
int main(int argc, char** argv) {
  if (argc < 8) return 2;
  int rows = stoi(argv[3]), cols = stoi(argv[4]), seed = stoi(argv[5]),
      n = rows * cols;
  auto dem = read_data<float>(argv[1], n);
  auto area = read_data<double>(argv[2], rows);
  vector<bool> seen(n);
  bool save = getenv("QATTARA_DRAINAGE") != nullptr;
  vector<int> downstream(save ? n : 0, -1);
  vector<float> access(save ? n : 0, INFINITY);
  using Entry = pair<float, int>;
  priority_queue<Entry, vector<Entry>, greater<Entry>> heap;
  deque<int> low;
  float level = dem[seed];
  heap.emplace(level, seed);
  seen[seed] = true;
  int bottom = floor(level), limit = 0;
  vector<double> a(1 - bottom), moment(1 - bottom);
  vector<int> marks;
  vector<double> join;
  for (int i = 8; i < argc; i++) {
    marks.push_back(stoi(argv[i]));
    join.push_back(NAN);
  }
  while (!heap.empty() || !low.empty()) {
    int i;
    if (!low.empty()) {
      i = low.front();
      low.pop_front();
    } else {
      level = heap.top().first;
      i = heap.top().second;
      heap.pop();
    }
    if (save) access[i] = level;
    int r = i / cols, c = i % cols, bin = int(floor(level)) + 1 - bottom;
    a[bin] += area[r];
    moment[bin] += area[r] * dem[i];
    for (size_t j = 0; j < marks.size(); j++)
      if (i == marks[j]) join[j] = level;
    auto visit = [&](int j) {
      if (seen[j] || dem[j] >= limit) return;
      seen[j] = true;
      if (save) downstream[j] = i;
      if (dem[j] <= level)
        low.push_back(j);
      else
        heap.emplace(dem[j], j);
    };
    if (c > 0) visit(i - 1);
    if (c + 1 < cols) visit(i + 1);
    if (r > 0) visit(i - cols);
    if (r + 1 < rows) visit(i + cols);
  }
  ofstream curve(argv[6]);
  curve << setprecision(14) << "z,A_km2,V_km3\n";
  curve << dem[seed] << ",0,0\n";
  double sum = 0, m = 0;
  for (int z = bottom + 1; z <= 0; z++) {
    sum += a[z - bottom];
    m += moment[z - bottom];
    curve << z << "," << sum << "," << (z * sum - m) / 1000. << "\n";
  }
  if (save) {
    string stem = getenv("QATTARA_DRAINAGE");
    ofstream(stem + "_next.bin", ios::binary)
        .write(reinterpret_cast<char*>(downstream.data()), n * sizeof(int));
    ofstream(stem + "_level.bin", ios::binary)
        .write(reinterpret_cast<char*>(access.data()), n * sizeof(float));
  }
  ofstream report(argv[7]);
  report << setprecision(12);
  for (double j : join) report << j << "\n";
}
