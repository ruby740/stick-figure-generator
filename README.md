# 简笔画生成器

## 项目简介
基于Python+OpenCV+Flask开发的简笔画生成应用，支持4种风格转换，作为数据科学与大数据技术专业的大作业项目。

## 技术栈
- 后端：Python 3.9+, Flask, OpenCV, NumPy
- 前端：HTML5, CSS3, JavaScript
- 图像处理：OpenCV传统算法

## 功能特性
1. **四种风格**：铅笔素描、轮廓提取、线条画、卡通简化
2. **参数调节**：线条强度滑块（1-10级）
3. **便捷操作**：拖拽上传、实时预览、一键下载
4. **自动清理**：自动删除过期临时文件，节省存储空间

## 安装与运行
1. 克隆项目
    
   git clone https://github.com/ruby740/stick-figure-generator
 
    cd stick-figure-generator
2. 创建虚拟环境并安装依赖

    python -m venv venv
   
    source venv/bin/activate # Linux/Mac
    
    venv\Scripts\activate # Windows
    
    pip install -r requirements.txt

4. 运行应用

    python app.py
4. 访问应用
打开浏览器访问：http://localhost:5000

## 项目结构
stick-figure-generator/

├── app.py # Flask主应用

├── requirements.txt # 依赖列表

├── .gitignore # Git忽略配置

├── static/

│ ├── css/ # 样式文件

│ ├── js/ # JavaScript文件

│ ├── uploads/ # 上传图片临时目录

│ └── results/ # 生成结果目录

├── templates/

│ └── index.html # 主页面

└── utils/

└── image_processor.py # 图像处理核心逻辑
## 实验效果
- 铅笔素描：模拟真实铅笔笔触，有明暗层次
- 轮廓提取：仅保留物体外轮廓，线条清晰
- 线条画：模拟手绘线条，有自然粗细变化
- 卡通简化：色块分明，边缘清晰，适合制作表情包

## 注意事项
1. 上传图片大小限制为16MB
2. 支持格式：PNG、JPG、JPEG、GIF
3. 生成的图片保存在`static/results/`目录
4. 临时文件每小时自动清理一次

## 开发记录
详见`AI_USAGE.md`文件，记录了与AI助手协作开发的全过程。