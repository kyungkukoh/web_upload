"""
라이브러리 없이 CSV 형태의 간단한 템플릿 생성
"""
import os

def create_csv_template():
    """CSV 형태의 템플릿 생성"""
    
    # 헤더 생성
    headers = ['행번호'] + [f'컬럼{i+1}' for i in range(10)]
    
    # CSV 내용 생성
    csv_content = []
    csv_content.append(','.join(headers))
    
    # 컬럼 설명 행 추가
    descriptions = ['설명'] + ['텍스트', '이미지파일명', '이미지파일명'] + ['텍스트'] * 7
    csv_content.append(','.join(descriptions))
    
    # 샘플 데이터 10행 추가
    sample_data = [
        ['행1', '제품A', 'product1.jpg', 'detail1.png', '100', '재고있음', '전자제품', '삼성', '2024', '신제품', '우수'],
        ['행2', '제품B', 'product2.jpg', 'detail2.png', '200', '재고부족', '가전제품', 'LG', '2023', '인기상품', '보통'],
        ['행3', '제품C', 'product3.jpg', 'detail3.png', '150', '재고있음', '컴퓨터', '애플', '2024', '프리미엄', '우수'],
        ['행4', '제품D', 'product4.jpg', 'detail4.png', '80', '재고있음', '스마트폰', '삼성', '2024', '베스트셀러', '우수'],
        ['행5', '제품E', 'product5.jpg', 'detail5.png', '300', '품절', '태블릿', '애플', '2023', '한정판', '우수'],
        ['행6', '서비스A', 'service1.jpg', 'info1.png', '50', '이용가능', '클라우드', 'AWS', '2024', '신규', '우수'],
        ['행7', '서비스B', 'service2.jpg', 'info2.png', '75', '이용가능', '데이터베이스', '오라클', '2023', '안정적', '보통'],
        ['행8', '도구A', 'tool1.jpg', 'manual1.png', '25', '재고있음', '개발도구', '마이크로소프트', '2024', '필수', '우수'],
        ['행9', '도구B', 'tool2.jpg', 'manual2.png', '40', '재고있음', '디자인', '어도비', '2023', '전문가용', '우수'],
        ['행10', '솔루션A', 'solution1.jpg', 'guide1.png', '500', '상담필요', '엔터프라이즈', 'IBM', '2024', '맞춤형', '우수']
    ]
    
    for row in sample_data:
        csv_content.append(','.join(row))
    
    # 빈 템플릿도 생성 (헤더와 설명만)
    template_content = [csv_content[0], csv_content[1]]  # 헤더와 설명행만
    for i in range(10):
        template_content.append(f'행{i+1},' + ',' * 9)  # 빈 데이터 행들
    
    # 파일 저장
    with open('template.csv', 'w', encoding='utf-8-sig') as f:
        f.write('\n'.join(template_content))
    
    with open('sample_data.csv', 'w', encoding='utf-8-sig') as f:
        f.write('\n'.join(csv_content))
    
    print("✅ CSV 템플릿이 생성되었습니다:")
    print("  - template.csv (빈 템플릿)")
    print("  - sample_data.csv (샘플 데이터 포함)")

def create_sample_images_simple():
    """간단한 텍스트 파일로 이미지 목록 생성"""
    
    upload_dir = 'static/uploads'
    os.makedirs(upload_dir, exist_ok=True)
    
    # 필요한 이미지 파일명들
    image_files = [
        'product1.jpg', 'product2.jpg', 'product3.jpg', 'product4.jpg', 'product5.jpg',
        'service1.jpg', 'service2.jpg', 'tool1.jpg', 'tool2.jpg', 'solution1.jpg',
        'detail1.png', 'detail2.png', 'detail3.png', 'detail4.png', 'detail5.png',
        'info1.png', 'info2.png', 'manual1.png', 'manual2.png', 'guide1.png'
    ]
    
    # 각 이미지 파일에 대해 더미 파일 생성
    for filename in image_files:
        filepath = os.path.join(upload_dir, filename)
        with open(filepath, 'w') as f:
            f.write(f"# 더미 이미지 파일: {filename}\n")
            f.write("# 실제 이미지로 교체하세요.\n")
        print(f"✅ 더미 파일 생성: {filename}")
    
    print(f"\n📁 {len(image_files)}개의 더미 이미지 파일이 생성되었습니다.")
    print(f"📍 위치: {os.path.abspath(upload_dir)}")
    print("⚠️  실제 이미지 파일로 교체하세요.")

if __name__ == "__main__":
    print("🚀 간단한 템플릿 생성 중...")
    create_csv_template()
    create_sample_images_simple()
    print("\n🎉 완료!")