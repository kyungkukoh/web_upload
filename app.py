from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, send_file
import os
from werkzeug.utils import secure_filename
import json
import pandas as pd
import openpyxl

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'

# 업로드 설정
UPLOAD_FOLDER = 'static/uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'webp'}
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_CONTENT_LENGTH

# 업로드 폴더가 없으면 생성
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit_form():
    try:
        # 폼 데이터 수집
        form_data = []
        
        for row in range(10):
            row_data = []
            
            for col in range(10):
                field_name = f'field_{row}_{col}'
                
                # 2번째, 3번째 컬럼 (인덱스 1, 2)은 이미지 처리
                if col == 1 or col == 2:
                    if field_name in request.files:
                        file = request.files[field_name]
                        if file and file.filename != '' and allowed_file(file.filename):
                            filename = secure_filename(file.filename)
                            # 고유한 파일명 생성
                            filename = f'row{row}_col{col}_{filename}'
                            file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                            file.save(file_path)
                            row_data.append(filename)
                        else:
                            row_data.append('')
                    else:
                        row_data.append('')
                else:
                    # 일반 텍스트 필드
                    value = request.form.get(field_name, '')
                    row_data.append(value)
            
            form_data.append(row_data)
        
        # JSON 파일로 데이터 저장
        import datetime
        save_data = {
            'timestamp': datetime.datetime.now().isoformat(),
            'data': form_data
        }
        
        with open('saved_data.json', 'w', encoding='utf-8') as f:
            json.dump(save_data, f, ensure_ascii=False, indent=2)
        
        print(f"데이터 저장 완료: {len([row for row in form_data if any(row)])} 행")
        
        flash('데이터가 성공적으로 저장되었습니다!', 'success')
        return redirect(url_for('index'))
        
    except Exception as e:
        flash(f'오류가 발생했습니다: {str(e)}', 'error')
        return redirect(url_for('index'))

@app.route('/load_excel', methods=['POST'])
def load_excel():
    """엑셀 파일에서 데이터를 로드하여 웹 폼에 채우기"""
    try:
        if 'excel_file' not in request.files:
            return jsonify({'success': False, 'message': '파일이 선택되지 않았습니다.'})
        
        file = request.files['excel_file']
        if file.filename == '':
            return jsonify({'success': False, 'message': '파일이 선택되지 않았습니다.'})
        
        if not file.filename.endswith(('.xlsx', '.xls')):
            return jsonify({'success': False, 'message': '엑셀 파일만 업로드 가능합니다.'})
        
        # 엑셀 파일 읽기 (헤더와 설명행 2개 건너뛰고 3행부터 실제 데이터 읽기)
        df = pd.read_excel(file, sheet_name='데이터입력템플릿', header=None, skiprows=2)
        
        # 데이터 변환 (첫 번째 컬럼은 행 라벨이므로 제외)
        form_data = {}
        for row_idx in range(min(10, len(df))):
            for col_idx in range(min(10, len(df.columns) - 1)):  # 첫 번째 컬럼 제외
                field_name = f'field_{row_idx}_{col_idx}'
                value = df.iloc[row_idx, col_idx + 1]  # 첫 번째 컬럼 건너뛰기
                
                # NaN 값 처리
                if pd.isna(value):
                    form_data[field_name] = ''
                else:
                    form_data[field_name] = str(value)
        
        return jsonify({'success': True, 'data': form_data})
        
    except Exception as e:
        return jsonify({'success': False, 'message': f'파일 처리 중 오류: {str(e)}'})

@app.route('/download_template')
def download_template():
    """엑셀 템플릿 다운로드"""
    try:
        # 템플릿 파일이 없으면 생성
        if not os.path.exists('excel_template.xlsx'):
            exec(open('create_excel_template.py').read())
        
        return send_file('excel_template.xlsx', as_attachment=True, download_name='데이터입력템플릿.xlsx')
    except Exception as e:
        flash(f'템플릿 다운로드 오류: {str(e)}', 'error')
        return redirect(url_for('index'))

@app.route('/view_data')
def view_data():
    # 저장된 데이터를 조회하는 페이지 (선택사항)
    return render_template('view_data.html')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)