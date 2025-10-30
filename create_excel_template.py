try:
    import pandas as pd
    import openpyxl
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    from openpyxl.utils import get_column_letter
except ImportError as e:
    print(f"필요한 라이브러리가 설치되지 않았습니다: {e}")
    print("다음 명령어로 설치하세요: pip install openpyxl pandas")
    exit(1)

def create_excel_template():
    """10x10 웹 입력폼에 맞는 엑셀 템플릿 생성"""
    
    # 워크북 생성
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "데이터입력템플릿"
    
    # 스타일 정의
    header_font = Font(bold=True, color="FFFFFF")
    header_fill = PatternFill(start_color="2196F3", end_color="2196F3", fill_type="solid")
    image_fill = PatternFill(start_color="FFE0B2", end_color="FFE0B2", fill_type="solid")
    border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )
    center_alignment = Alignment(horizontal='center', vertical='center')
    
    # 헤더 행 생성 (A1:K1)
    headers = ['행/열'] + [f'컬럼 {i+1}' for i in range(10)]
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = center_alignment
        cell.border = border
    
    # 이미지 컬럼 표시 (컬럼 2, 3)
    ws.cell(row=2, column=2, value="(이미지파일명)")
    ws.cell(row=2, column=3, value="(이미지파일명)")
    ws.cell(row=2, column=2).fill = image_fill
    ws.cell(row=2, column=3).fill = image_fill
    ws.cell(row=2, column=2).font = Font(italic=True, size=9)
    ws.cell(row=2, column=3).font = Font(italic=True, size=9)
    ws.cell(row=2, column=2).alignment = center_alignment
    ws.cell(row=2, column=3).alignment = center_alignment
    
    # 데이터 행 생성 (3행부터 12행까지)
    for row in range(3, 13):  # 3~12행 (실제 데이터 행 1~10)
        # 행 헤더
        row_header = f'행 {row-2}'
        cell = ws.cell(row=row, column=1, value=row_header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color="E3F2FD", end_color="E3F2FD", fill_type="solid")
        cell.alignment = center_alignment
        cell.border = border
        
        # 데이터 셀
        for col in range(2, 12):  # B~K열 (컬럼 1~10)
            cell = ws.cell(row=row, column=col)
            cell.border = border
            cell.alignment = center_alignment
            
            # 이미지 컬럼 스타일링
            if col == 2 or col == 3:  # 컬럼 2, 3 (이미지)
                cell.fill = image_fill
    
    # 열 너비 조정
    ws.column_dimensions['A'].width = 12
    for col in range(2, 12):
        ws.column_dimensions[get_column_letter(col)].width = 15
    
    # 행 높이 조정
    for row in range(1, 13):
        ws.row_dimensions[row].height = 25
    
    # 안내사항 추가 (별도 시트)
    info_ws = wb.create_sheet("사용안내")
    info_data = [
        ["10x10 데이터 입력 템플릿 사용 안내"],
        [""],
        ["1. 데이터입력템플릿 시트에서 데이터를 입력하세요"],
        ["2. 컬럼 2, 3은 이미지 파일명을 입력하세요 (예: image1.jpg)"],
        ["3. 이미지 파일은 static/uploads 폴더에 미리 업로드해야 합니다"],
        ["4. 텍스트 데이터는 다른 컬럼에 자유롭게 입력하세요"],
        ["5. 저장 후 웹 애플리케이션에서 '엑셀에서 불러오기' 기능을 사용하세요"],
        [""],
        ["지원 이미지 형식: JPG, PNG, GIF, BMP, WEBP"],
        ["최대 파일 크기: 16MB"]
    ]
    
    for row, data in enumerate(info_data, 1):
        info_ws.cell(row=row, column=1, value=data[0])
        if row == 1:
            info_ws.cell(row=row, column=1).font = Font(bold=True, size=14)
    
    info_ws.column_dimensions['A'].width = 60
    
    # 파일 저장
    wb.save("excel_template.xlsx")
    print("✅ 엑셀 템플릿이 생성되었습니다: excel_template.xlsx")

def create_sample_data():
    """샘플 데이터가 포함된 엑셀 파일 생성"""
    
    # 기본 템플릿 생성
    create_excel_template()
    
    # 샘플 데이터로 채우기
    wb = openpyxl.load_workbook("excel_template.xlsx")
    ws = wb["데이터입력템플릿"]
    
    # 샘플 데이터
    sample_data = [
        ["제품A", "product1.jpg", "detail1.png", "100", "재고있음", "전자제품", "삼성", "2024", "신제품", "우수"],
        ["제품B", "product2.jpg", "detail2.png", "200", "재고부족", "가전제품", "LG", "2023", "인기상품", "보통"],
        ["제품C", "product3.jpg", "detail3.png", "150", "재고있음", "컴퓨터", "애플", "2024", "프리미엄", "우수"],
        ["제품D", "product4.jpg", "detail4.png", "80", "재고있음", "스마트폰", "삼성", "2024", "베스트셀러", "우수"],
        ["제품E", "product5.jpg", "detail5.png", "300", "품절", "태블릿", "애플", "2023", "한정판", "우수"],
        ["서비스A", "service1.jpg", "info1.png", "50", "이용가능", "클라우드", "AWS", "2024", "신규", "우수"],
        ["서비스B", "service2.jpg", "info2.png", "75", "이용가능", "데이터베이스", "오라클", "2023", "안정적", "보통"],
        ["도구A", "tool1.jpg", "manual1.png", "25", "재고있음", "개발도구", "마이크로소프트", "2024", "필수", "우수"],
        ["도구B", "tool2.jpg", "manual2.png", "40", "재고있음", "디자인", "어도비", "2023", "전문가용", "우수"],
        ["솔루션A", "solution1.jpg", "guide1.png", "500", "상담필요", "엔터프라이즈", "IBM", "2024", "맞춤형", "우수"]
    ]
    
    # 데이터 입력
    for row_idx, row_data in enumerate(sample_data, 3):  # 3행부터 시작
        for col_idx, value in enumerate(row_data, 2):  # B열부터 시작
            ws.cell(row=row_idx, column=col_idx, value=value)
    
    # 샘플 데이터 파일로 저장
    wb.save("excel_sample_data.xlsx")
    print("✅ 샘플 데이터가 포함된 엑셀 파일이 생성되었습니다: excel_sample_data.xlsx")

if __name__ == "__main__":
    # 빈 템플릿 생성
    create_excel_template()
    
    # 샘플 데이터 포함 파일 생성
    create_sample_data()