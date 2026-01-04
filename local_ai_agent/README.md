
演示视频（7分钟）
由于文件太大我放在百度网盘里了，地址如下：通过网盘分享的文件：meeting_03.mp4
链接: https://pan.baidu.com/s/1COdP42xqoqjogbnZhGmQZw 提取码: 6666 
--来自百度网盘超级会员v3的分享
<img width="576" height="414" alt="image" src="https://github.com/user-attachments/assets/fe8f22b0-2b9f-4627-8ade-a973afaf98fe" />
<img width="1079" height="720" alt="image" src="https://github.com/user-attachments/assets/90120c1b-538b-4cfe-a8e3-b71dcf28e5e7" />



一、智能文献管理（Paper Management）
1️⃣ 添加并自动分类单篇论文

对单个 PDF 文献进行语义分析，自动分类到 CV / NLP / RL 等主题目录，并写入向量数据库。

python main.py add_paper "<PDF_PATH>"


示例：

python main.py add_paper "./demo/paper/Attention is all you need.pdf"

2️⃣ 批量整理论文文件夹（一键整理）

扫描指定文件夹中的所有 PDF 文件，自动识别主题并归档到对应子目录。

python main.py organize_papers "<FOLDER_PATH>"


示例：

python main.py organize_papers "./demo/paper"

3️⃣ 语义搜索论文（返回候选文件列表）

使用自然语言查询，从本地论文库中检索语义相关的论文文件。

python main.py search_paper "<QUERY>"


示例：

python main.py search_paper "Transformer 的核心架构是什么？"

4️⃣ 文件索引模式（仅返回文件路径）

仅返回最相关的论文文件路径，方便快速定位文献，不显示距离等信息。

python main.py search_paper "<QUERY>" --files_only


示例：

python main.py search_paper "Transformer architecture" --files_only

5️⃣ 控制返回数量（Top-K）
python main.py search_paper "<QUERY>" --top_k 3


示例：

python main.py search_paper "reinforcement learning policy gradient" --top_k 3

二、智能图像管理（Image Management）
6️⃣ 建立本地图像索引（首次或新增图片后执行）

对指定图片目录进行扫描，提取图像特征并写入向量数据库。

python main.py build_image_index --image_dir "<IMAGE_FOLDER>"


示例：

python main.py build_image_index --image_dir "./demo/image"


⚠️ 说明：

该操作只需在首次使用或新增大量图片后执行

如果删除了 chroma_db，需要重新运行该命令

7️⃣ 以文搜图（Text-to-Image Search）

使用自然语言描述，从本地图片库中查找最匹配的图像。

python main.py search_image "<TEXT_DESCRIPTION>"


示例：

python main.py search_image "雪地上的小狗"
python main.py search_image "海边的日落"
python main.py search_image "一只猫趴在沙发上"

三、使用流程示例（推荐）
# 1. 批量整理论文
python main.py organize_papers "./demo/paper"

# 2. 语义搜索论文
python main.py search_paper "Transformer 的核心架构是什么？" --files_only

# 3. 建立图片索引
python main.py build_image_index --image_dir "./demo/image"

# 4. 以文搜图
python main.py search_image "雪地上的小狗"
