# Python Interview Kit

常見演算法與資料結構實作，涵蓋 SDET/SWE 技術面試必備主題。

## 專案結構

```
.
├── src/
│   ├── two_pointers.py      # 雙指標（Two Sum）
│   ├── sliding_window.py    # 滑動視窗（Max Subarray Sum）
│   ├── dfs_bfs.py           # DFS/BFS（Number of Islands）
│   └── binary_search.py     # 二分搜尋（Binary Search）
└── tests/
    ├── test_two_pointers.py
    ├── test_sliding_window.py
    ├── test_dfs_bfs.py
    └── test_binary_search.py
```

## 快速啟動

```bash
# 1. 建立虛擬環境
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 2. 安裝測試依賴
pip install -e ".[test]"

# 3. 執行所有測試
pytest

# 4. 執行特定測試
pytest tests/test_two_pointers.py -v
pytest tests/test_binary_search.py -v
pytest tests/test_dfs_bfs.py -v
pytest tests/test_sliding_window.py -v

# 5. 執行測試並顯示詳細輸出
pytest -v
```

## 演算法主題

| 演算法 | 時間複雜度 | 空間複雜度 | 適用場景 |
|--------|-----------|-----------|----------|
| Two Sum (Hash Map) | O(n) | O(n) | 未排序陣列找配對 |
| Two Sum (Two Pointers) | O(n) | O(1) | 已排序陣列找配對 |
| Sliding Window | O(n) | O(1) | 子陣列/子字串問題 |
| DFS/BFS | O(V+E) | O(V) | 圖/樹遍歷、連通性 |
| Binary Search | O(log n) | O(1) | 有序陣列查找 |

### 1. Two Sum（兩數之和）

#### 解法一：Hash Map（適用於未排序陣列）
**應用場景**：一般陣列查找配對
**時間複雜度**：O(n)
**空間複雜度**：O(n)

```python
from two_pointers import two_pointer

# 在未排序陣列中找到兩數之和等於 target
result = two_pointer([3, 2, 4], 6)  # [1, 2]  (2+4=6)
result = two_pointer([2, 7, 11, 15], 9)  # [0, 1]  (2+7=9)
```

**LeetCode 題目**：
- Two Sum (LeetCode 1)

#### 解法二：Two Pointers（僅適用於已排序陣列）
**應用場景**：有序陣列、回文判斷、區間問題
**時間複雜度**：O(n)
**空間複雜度**：O(1)

```python
from two_pointers import two_pointer_sorted

# 在已排序陣列中找到兩數之和等於 target（節省空間）
result = two_pointer_sorted([1, 2, 3, 4, 6], 7)  # [0, 4]  (1+6=7)
```

**LeetCode 題目**：
- Two Sum II - Input Array Is Sorted (LeetCode 167)
- Container With Most Water (LeetCode 11)
- Valid Palindrome (LeetCode 125)

**面試重點**：
- Hash Map：通用但需額外空間
- Two Pointers：需已排序但空間優化（O(1)）
- 面試時可先問：「陣列是否已排序？」來選擇最佳解法

### 2. Sliding Window（滑動視窗）
**應用場景**：子陣列問題、字串匹配
**時間複雜度**：O(n)
**空間複雜度**：O(1) 或 O(k)

```python
from sliding_window import max_subarray_sum

# 找出長度為 k 的子陣列最大和
result = max_subarray_sum([1, 2, 3, 4, 5], k=2)  # 9 (4+5)
```

**常見題目**：
- Maximum Average Subarray (LeetCode 643)
- Longest Substring Without Repeating Characters (LeetCode 3)
- Minimum Window Substring (LeetCode 76)

### 3. DFS/BFS（深度/廣度優先搜尋）
**應用場景**：圖遍歷、樹遍歷、島嶼問題
**時間複雜度**：O(V + E) 或 O(m × n) for grid
**空間複雜度**：O(V) or O(h) for recursion depth

```python
from dfs_bfs import num_islands

# 計算 2D grid 中島嶼數量（連通區域）
grid = [
    ["1", "1", "0"],
    ["0", "1", "0"],
    ["1", "0", "1"]
]
count = num_islands(grid)  # 3
```

**常見題目**：
- Number of Islands (LeetCode 200)
- Clone Graph (LeetCode 133)
- Pacific Atlantic Water Flow (LeetCode 417)

### 4. Binary Search（二分搜尋）
**應用場景**：有序陣列查找、搜尋空間問題
**時間複雜度**：O(log n)
**空間複雜度**：O(1)

```python
from binary_search import binary_search

# 在有序陣列中查找目標值的索引
index = binary_search([1, 2, 3, 4, 5], 4)  # 3
```

**常見題目**：
- Binary Search (LeetCode 704)
- Search in Rotated Sorted Array (LeetCode 33)
- Find First and Last Position (LeetCode 34)

## 測試驅動開發（TDD）

每個演算法都有對應的測試案例，涵蓋：
- ✅ 基本功能測試（happy path）
- ✅ 邊界條件測試（edge cases）
- ✅ 異常情況測試（error handling）

範例：
```python
# tests/test_two_pointers.py
def test_two_sum_basic():
    assert two_sum([1,2,3,4,6], 7) == [0,4]

def test_two_sum_none():
    assert two_sum([1,2,3], 100) is None  # 找不到時回傳 None
```

## 面試技巧

### 1. 釐清需求（5 分鐘）
- 輸入格式？有序嗎？有重複嗎？
- 輸出格式？回傳索引還是值？
- 邊界條件？空陣列？負數？

### 2. 說明思路（3 分鐘）
- 先說暴力解法（brute force）
- 再說優化方法（時間/空間權衡）
- 分析時間與空間複雜度

### 3. 實作與測試（15 分鐘）
- 寫出主要邏輯
- 邊寫邊說明（communicate while coding）
- 主動提出測試案例

### 4. 優化與討論（5 分鐘）
- 討論 trade-offs
- 提出其他解法
- 詢問 follow-up questions

## 延伸學習

- **動態規劃**：Climbing Stairs, Coin Change, Longest Increasing Subsequence
- **回溯法**：Permutations, Subsets, N-Queens
- **貪心演算法**：Jump Game, Meeting Rooms, Gas Station
- **堆積/優先佇列**：Kth Largest Element, Merge K Sorted Lists
- **字串演算法**：KMP, Rabin-Karp, Trie

## 參考資源

- [LeetCode](https://leetcode.com/) - 題庫練習
- [NeetCode](https://neetcode.io/) - 精選 150 題
- [Grind 75](https://www.techinterviewhandbook.org/grind75) - 刷題計畫
- [Big-O Cheat Sheet](https://www.bigocheatsheet.com/) - 複雜度速查
