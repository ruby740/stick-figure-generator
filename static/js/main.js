
        document.addEventListener('DOMContentLoaded', function() {
            const uploadArea = document.getElementById('uploadArea');
            const fileInput = document.getElementById('fileInput');
            const imagePreview = document.getElementById('imagePreview');
            const generateBtn = document.getElementById('generateBtn');
            const resetBtn = document.getElementById('resetBtn');
            const downloadBtn = document.getElementById('downloadBtn');
            const newImageBtn = document.getElementById('newImageBtn');
            const resultImage = document.getElementById('resultImage');
            const loadingIndicator = document.getElementById('loadingIndicator');
            const styleSelect = document.getElementById('styleSelect');
            const intensityRange = document.getElementById('intensityRange');

            let currentImage = null;
            let generatedSketchUrl = null;

            uploadArea.addEventListener('click', () => fileInput.click());

            uploadArea.addEventListener('dragover', (e) => {
                e.preventDefault();
                uploadArea.style.borderColor = '#7c8b96';
                uploadArea.style.backgroundColor = '#f0f2f5';
            });

            uploadArea.addEventListener('dragleave', () => {
                uploadArea.style.borderColor = '#b8c1cc';
                uploadArea.style.backgroundColor = '#fafbfc';
            });

            uploadArea.addEventListener('drop', (e) => {
                e.preventDefault();
                uploadArea.style.borderColor = '#b8c1cc';
                uploadArea.style.backgroundColor = '#fafbfc';

                if (e.dataTransfer.files.length) {
                    fileInput.files = e.dataTransfer.files;
                    handleImageUpload(e.dataTransfer.files[0]);
                }
            });

            fileInput.addEventListener('change', (e) => {
                if (e.target.files.length) {
                    handleImageUpload(e.target.files[0]);
                }
            });

            function handleImageUpload(file) {
                if (!file.type.match('image.*')) {
                    alert('请选择图片文件 (JPG, PNG 等)');
                    return;
                }

                if (file.size > 5 * 1024 * 1024) {
                    alert('图片大小不能超过 5MB');
                    return;
                }

                const reader = new FileReader();
                reader.onload = function(e) {
                    currentImage = e.target.result;
                    imagePreview.innerHTML = `<img src="${currentImage}" alt="预览图片">`;
                };
                reader.readAsDataURL(file);
            }

            generateBtn.addEventListener('click', function() {
                if (!fileInput.files.length) {
                    alert('请先上传图片');
                    return;
                }

                loadingIndicator.style.display = 'block';
                generateBtn.disabled = true;

                const formData = new FormData();
                formData.append('image', fileInput.files[0]);
                formData.append('style', styleSelect.value);
                formData.append('intensity', intensityRange.value);

                fetch('/api/generate-sketch', {
                    method: 'POST',
                    body: formData
                })
                .then(response => response.json())
                .then(data => {
                    if (data.success) {
                        resultImage.innerHTML = `<img src="${data.sketch_url}" alt="生成的简笔画">`;
                        generatedSketchUrl = data.sketch_url;
                        downloadBtn.disabled = false;
                    } else {
                        alert('生成失败: ' + data.error);
                    }
                })
                .catch(error => {
                    console.error('Error:', error);
                    alert('请求失败，请检查后端服务是否运行');
                })
                .finally(() => {
                    loadingIndicator.style.display = 'none';
                    generateBtn.disabled = false;
                });
            });

            downloadBtn.addEventListener('click', function() {
                if (!generatedSketchUrl) {
                    alert('请先生成简笔画');
                    return;
                }

                const link = document.createElement('a');
                link.href = generatedSketchUrl;
                link.download = `简笔画_${styleSelect.value}_${new Date().getTime()}.png`;
                document.body.appendChild(link);
                link.click();
                document.body.removeChild(link);
            });

            resetBtn.addEventListener('click', function() {
                fileInput.value = '';
                currentImage = null;
                generatedSketchUrl = null;
                imagePreview.innerHTML = `
                    <div style="text-align: center; color: #8a9ba8;">
                        <i class="fas fa-image" style="font-size: 3rem; margin-bottom: 10px;"></i>
                        <p>图片预览区域</p>
                    </div>
                `;
                resultImage.innerHTML = `
                    <div style="text-align: center; color: #8a9ba8;">
                        <i class="fas fa-drafting-compass" style="font-size: 3rem; margin-bottom: 10px;"></i>
                        <p>简笔画将在此处显示</p>
                    </div>
                `;
                downloadBtn.disabled = true;
                styleSelect.value = 'sketch';
                intensityRange.value = 5;
            });

            newImageBtn.addEventListener('click', function() {
                resetBtn.click();
                uploadArea.scrollIntoView({ behavior: 'smooth' });
            });
        });
