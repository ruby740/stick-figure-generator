import os
import time
import glob
import uuid
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
from utils.image_processor import generate_sketch

app = Flask(__name__)

# ====== 基础配置 ======
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['RESULT_FOLDER'] = 'static/results'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 最大上传16MB
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}


# ====== 自动清理过期文件 ======
def clean_old_files(folder, max_age_hours=1):
    now = time.time()
    for file_path in glob.glob(os.path.join(folder, '*')):
        if os.path.isfile(file_path) and os.stat(file_path).st_mtime < now - max_age_hours * 3600:
            os.remove(file_path)


# 启动前创建目录并清理旧文件
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['RESULT_FOLDER'], exist_ok=True)
clean_old_files(app.config['UPLOAD_FOLDER'])
clean_old_files(app.config['RESULT_FOLDER'])


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


# ====== 路由 ======
@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/generate-sketch', methods=['POST'])
def api_generate_sketch():
    try:
        if 'image' not in request.files:
            return jsonify({'error': '未上传图片'}), 400

        file = request.files['image']
        if file.filename == '':
            return jsonify({'error': '未选择文件'}), 400

        if not allowed_file(file.filename):
            return jsonify({'error': '仅支持png/jpg/jpeg/gif格式'}), 400

        style = request.form.get('style', 'sketch')
        intensity = int(request.form.get('intensity', 5))
        intensity = max(1, min(10, intensity))

        filename = f"{uuid.uuid4()}_{secure_filename(file.filename)}"
        upload_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(upload_path)

        result_path = generate_sketch(upload_path, style, intensity)
        sketch_url = '/' + result_path.replace('\\', '/')

        return jsonify({
            'success': True,
            'sketch_url': sketch_url,
            'message': '生成成功'
        })

    except Exception as e:
        print(f"❌ 生成失败：{str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': f'处理失败: {str(e)}'}), 500


if __name__ == '__main__':
    app.run(debug=True, port=5000)