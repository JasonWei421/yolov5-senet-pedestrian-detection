# YOLOv5-SENet Pedestrian Detection

基于 PyTorch 的行人目标检测项目，模型主体来自 YOLOv5，并加入 SENet 相关模块。项目支持命令行图片检测、Web 页面上传检测、训练和 mAP 评估。

## Features

- 使用 YOLOv5 结构进行行人检测
- 集成 SENet 模块相关代码
- 提供 Flask Web 页面，支持上传图片并展示检测结果
- 支持单张图片、视频、FPS、目录批量检测等模式
- 支持 VOC 格式数据集训练和评估

## Project Structure

```text
.
├── web.py                  # Flask Web 检测入口
├── predict.py              # 命令行/视频/FPS/批量检测入口
├── train.py                # 模型训练入口
├── get_map.py              # mAP 评估入口
├── yolo.py                 # YOLO 模型加载、推理和绘图逻辑
├── nets/                   # 网络结构
├── utils/                  # 训练、数据加载、评估工具
├── utils_coco/             # COCO 相关工具
├── model_data/             # 类别、anchors、字体等小配置文件
├── templates/              # Web 页面模板
├── static/                 # Web 上传与检测结果输出目录
├── img/                    # 示例测试图片
├── logs/                   # 权重文件目录，不提交 .pth 权重
└── docs/                   # 项目补充说明
```

## Environment

建议使用 Python 3.8 或 Python 3.9。

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

如果只使用 CPU 推理，当前 `yolo.py` 中默认 `cuda=False`。如果有可用 NVIDIA GPU 和 CUDA 版 PyTorch，可以改成 `cuda=True`。

## Weights

GitHub 普通仓库不适合直接提交大型 `.pth` 权重文件。默认推理权重路径为：

```text
logs/best_epoch_weights.pth
```

请把训练好的权重文件放到该路径。更多说明见 [docs/weights.md](docs/weights.md)。

## Run Web Demo

```powershell
.\.venv\Scripts\activate
python web.py
```

浏览器打开：

```text
http://127.0.0.1:5000
```

选择图片后点击 `Run Detection`，页面会同时显示原图和检测结果。

## Run Single Image Detection

```powershell
.\.venv\Scripts\activate
python predict.py
```

默认模式为 `predict`，可以输入示例图片路径：

```text
img/street.jpg
```

如果需要切换视频检测、FPS 测试、批量检测或 ONNX 导出，可修改 `predict.py` 中的 `mode`。

## Training

训练数据使用 VOC 格式。数据集目录结构参考：

```text
VOCdevkit/
└── VOC2007/
    ├── Annotations/
    ├── JPEGImages/
    └── ImageSets/Main/
```

常规流程：

```powershell
python voc_annotation.py
python train.py
```

训练前请检查 `train.py` 中的类别文件、输入尺寸、batch size、预训练权重等参数。

## Evaluation

```powershell
python get_map.py
```

评估结果会输出到 `map_out/`。该目录属于运行产物，不提交到 GitHub。

## GitHub Notes

以下内容已被 `.gitignore` 排除，不会上传：

- `.venv/`
- `VOCdevkit/`
- `logs/*.pth`
- `map_out/`
- `img_crop/`
- `results/`
- `static/uploads/`
- `static/results/`

如果需要分享权重，建议使用 GitHub Release、网盘或其他文件托管方式。
