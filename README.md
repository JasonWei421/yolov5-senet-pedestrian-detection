# 基于 YOLOv5-SENet 的拥挤场景行人重识别算法改进｜本科毕业设计

项目名称按本科毕业设计既有材料保留。当前仓库的可运行入口主要覆盖行人检测、模型训练、mAP 评估及 Flask 网页演示，项目名称不意味着仓库另有完整身份关联或跨摄像头 Re-ID 管线。

## 个人工作与技术重点

韦京良的本科毕业设计。基于现有 YOLOv5/PyTorch 工程融入 SENet 模块，围绕拥挤行人场景开展训练与评估，包含 WiderPerson/CrowdHuman 相关实验。

- 网络结构与注意力模块：见 `nets/`。
- 数据准备、训练、推理与评估分别提供入口，避免只提交网络定义而无法复查流程。
- Flask 图片上传演示将检测结果直观呈现；大型权重与数据集单独提供，不混入源码仓库。
- 简历记录的 CrowdHuman 测试集 mAP 从 65.53% 提升至 68.72%，属于原项目报告口径，本次发布未重新训练或复算；不能换算为未经验证的业务效果或跨协议比较。

沿用现有开源工程和许可证，不将基础 YOLOv5 工程归为个人从零实现。运行、权重与训练说明如下。

这是一个基于 PyTorch 的行人检测项目，模型主体来自 YOLOv5，并加入 SENet 相关模块。项目当前主要有三种使用方式：

1. 用 `predict.py` 测试单张图片、视频、FPS 或文件夹图片。
2. 用 `web.py` 启动网页，在浏览器里上传图片检测。
3. 用 `get_map.py` 在 VOC 格式数据集上计算 mAP 等评估结果。

这三种方式不是同一个入口，运行目的也不一样。只想演示效果时，优先用网页版；只想快速测一张图片时，用 `predict.py`；要跑论文或报告里的数据指标时，用 `get_map.py`。

## Project Structure

```text
.
├── web.py                  # Flask 网页检测入口
├── predict.py              # 单图、视频、FPS、文件夹检测入口
├── train.py                # 训练入口
├── get_map.py              # mAP 评估入口
├── yolo.py                 # 模型加载、推理、画框逻辑
├── nets/                   # 网络结构
├── utils/                  # 训练、数据加载、评估工具
├── utils_coco/             # COCO 相关工具
├── model_data/             # 类别文件、anchors、字体等配置
├── templates/              # 网页模板
├── static/                 # 网页上传图片和检测结果输出目录
├── img/                    # 示例测试图片
├── logs/                   # 权重文件目录
└── docs/                   # 补充说明
```

## Environment

建议使用 Python 3.8 或 Python 3.9。

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

当前项目按 CPU 推理配置，`yolo.py` 中默认：

```python
"cuda": False
```

如果电脑有 NVIDIA GPU，并且安装的是 CUDA 版 PyTorch，可以把它改成 `True`。

## Weights

默认检测权重路径是：

```text
logs/best_epoch_weights.pth
```

也就是说，运行检测或评估前，需要确保这个文件存在。GitHub 普通仓库不适合直接上传大型 `.pth` 权重文件，所以权重文件没有提交到仓库。更多说明见 [docs/weights.md](docs/weights.md)。

默认类别文件是：

```text
model_data/Person.txt
```

默认 anchors 文件是：

```text
model_data/yolo_anchors.txt
```

这些路径在 `yolo.py` 的 `_defaults` 中配置。

## Run Web Demo

网页版适合演示和日常测试。运行后可以在浏览器中选择图片，页面会同时显示原图和检测结果。

```powershell
.\.venv\Scripts\activate
python web.py
```

然后打开浏览器访问：

```text
http://127.0.0.1:5000
```

使用步骤：

1. 点击 `Choose File` 选择图片。
2. 点击 `Run Detection`。
3. 左侧显示原图，右侧显示检测后的图片。

网页上传图片会临时保存到：

```text
static/uploads/
```

网页检测结果会保存到：

```text
static/results/
```

这两个目录属于运行结果，不会上传到 GitHub。

## Run One Image

如果只想测试一张图片，可以运行：

```powershell
.\.venv\Scripts\activate
python predict.py
```

程序启动后会提示：

```text
Input image filename:
```

输入示例图片路径即可：

```text
img/street.jpg
```

或者：

```text
img/image.jpg
```

检测完成后会弹出结果图片窗口。这个方式适合快速确认模型能不能正常加载和推理。

`predict.py` 里还有其他模式，通过修改文件顶部附近的 `mode` 切换：

```python
mode = "predict"
```

常用模式说明：

| mode | 作用 |
| --- | --- |
| `predict` | 单张图片检测 |
| `video` | 摄像头或视频检测 |
| `fps` | 测试推理速度 |
| `dir_predict` | 批量检测文件夹中的图片 |
| `heatmap` | 生成热力图 |
| `export_onnx` | 导出 ONNX 模型 |
| `predict_onnx` | 使用 ONNX 模型预测 |

如果使用 `dir_predict`，默认读取：

```text
img/
```

默认输出到：

```text
img_out/
```

## Run Evaluation Results

如果要跑数据集评估结果，比如 mAP，需要使用：

```powershell
.\.venv\Scripts\activate
python get_map.py
```

这个入口和单张图片检测、网页版检测都不同。它不是让你上传一张图片，而是读取 VOC 格式测试集，批量生成预测结果，再计算指标。

默认数据集目录是：

```text
VOCdevkit/VOC2007/
```

需要包含这些文件：

```text
VOCdevkit/VOC2007/JPEGImages/      # 测试图片
VOCdevkit/VOC2007/Annotations/     # XML 标注
VOCdevkit/VOC2007/ImageSets/Main/test.txt
```

`get_map.py` 中默认配置：

```python
map_mode = 0
classes_path = "model_data/Human.txt"
MINOVERLAP = 0.5
VOCdevkit_path = "VOCdevkit"
```

`map_mode = 0` 表示完整评估流程：

1. 生成预测框结果。
2. 读取真实标注框。
3. 计算 VOC mAP。

评估输出目录是：

```text
map_out/
```

常见结果文件包括：

```text
map_out/detection-results/
map_out/ground-truth/
map_out/results/results.txt
map_out/results/mAP.png
```

注意：`get_map.py` 的 `classes_path` 要和评估数据集类别一致。如果你的评估数据是行人类别，但类别文件使用不一致，mAP 结果会不正确。

## Training

训练入口是：

```powershell
.\.venv\Scripts\activate
python train.py
```

训练前需要准备 VOC 格式数据集：

```text
VOCdevkit/
└── VOC2007/
    ├── Annotations/
    ├── JPEGImages/
    └── ImageSets/Main/
```

如果需要重新生成训练集和验证集路径文件，运行：

```powershell
python voc_annotation.py
```

训练前重点检查 `train.py` 中这些配置：

```python
classes_path = "model_data/Human.txt"
model_path = ...
input_shape = ...
batch_size = ...
```

训练完成后的权重一般保存在：

```text
logs/
```

如果想让网页版和 `predict.py` 使用新训练出的权重，需要把 `yolo.py` 中的 `model_path` 改到对应的 `.pth` 文件。

## Other Entry Points

除了前面几种主要运行方式，项目里还有一些辅助脚本。它们不是每天都需要运行，但在训练、调参或写报告时可能会用到。

| 文件 | 用途 | 什么时候用 |
| --- | --- | --- |
| `voc_annotation.py` | 生成 VOC 训练所需的 `2007_train.txt`、`2007_val.txt` | 换了新数据集、重新划分训练集/验证集时 |
| `kmeans_for_anchors.py` | 根据 VOC 标注框重新聚类 anchors | 数据集目标尺寸和默认 anchors 差异很大时 |
| `summary.py` | 打印模型结构、参数量和 FLOPs | 写报告、分析模型复杂度时 |
| `utils_coco/get_map_coco.py` | 使用 COCO 格式数据集计算 COCO mAP | 数据集是 COCO 格式，而不是 VOC 格式时 |
| `utils_coco/coco_annotation.py` | COCO 数据集标注转换辅助脚本 | 处理 COCO 数据集时 |

### Generate VOC Train Files

如果你准备了新的 VOC 数据集，需要先检查 `voc_annotation.py` 中的：

```python
annotation_mode = 2
classes_path = "model_data/Human.txt"
VOCdevkit_path = "VOCdevkit"
```

然后运行：

```powershell
python voc_annotation.py
```

它会在项目根目录生成：

```text
2007_train.txt
2007_val.txt
```

这些文件是训练时读取图片和标注框用的中间文件。

### Recalculate Anchors

如果自己的数据集目标框尺寸分布和默认 anchors 不匹配，可以运行：

```powershell
python kmeans_for_anchors.py
```

默认读取：

```text
VOCdevkit/VOC2007/Annotations/
```

它会根据 XML 标注统计目标框尺寸，并给出新的 anchors。一般情况下不需要跑，只有训练效果不稳定或数据集目标尺寸很特殊时再考虑。

### Check Model Size

如果需要查看模型结构、参数量和 FLOPs：

```powershell
python summary.py
```

这个脚本主要用于报告或论文中的模型复杂度说明，不用于检测图片。

### COCO Evaluation

如果数据集是 COCO 格式，可以使用：

```powershell
python utils_coco/get_map_coco.py
```

默认配置在文件顶部：

```python
cocoGt_path = "coco_dataset/annotations/instances_val2017.json"
dataset_img_path = "coco_dataset/val2017"
```

如果你的数据集不是 COCO 格式，就不要用这个入口，直接使用 `get_map.py` 跑 VOC mAP 即可。

## GitHub Notes

以下内容不会上传到 GitHub：

- `.venv/`
- `VOCdevkit/`
- `logs/*.pth`
- `map_out/`
- `img_crop/`
- `results/`
- `static/uploads/`
- `static/results/`
- `img_out/`

如果需要分享权重文件，建议使用 GitHub Release、网盘或其他文件托管方式。
