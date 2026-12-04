# pairwise-offline-audio-cache

## 领域

应用开发

## 主题

离线音频缓存与清理

## 说明

文件按内容标识、清理按播放占用、缓存按账号隔离。

## 目录

- `mobile/__init__.py`
- `mobile/audiocache.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_audiocache.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
