# pairwise-selection-rewrite

## 领域

应用开发

## 主题

选段改写回填与撤销

## 说明

替换按区间校验、光标按新长度定位、撤销按分层记录。

## 目录

- `ai/__init__.py`
- `ai/rewrite.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_rewrite.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
