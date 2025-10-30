try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError as e:
    print(f"필요한 라이브러리가 설치되지 않았습니다: {e}")
    print("다음 명령어로 설치하세요: pip install Pillow")
    exit(1)

import os
import random

def create_sample_image(filename, text, size=(400, 300), bg_color=None):
    """샘플 이미지 생성"""
    
    # 배경색 랜덤 생성 (파스텔 톤)
    if bg_color is None:
        bg_color = (
            random.randint(200, 255),
            random.randint(200, 255),
            random.randint(200, 255)
        )
    
    # 이미지 생성
    img = Image.new('RGB', size, bg_color)
    draw = ImageDraw.Draw(img)
    
    # 텍스트 색상 (배경과 대비되는 어두운 색)
    text_color = (50, 50, 50)
    
    try:
        # 폰트 설정 (시스템 기본 폰트 사용)
        font_size = 24
        try:
            # Windows 기본 폰트 시도
            font = ImageFont.truetype("arial.ttf", font_size)
        except:
            try:
                # 다른 폰트 시도
                font = ImageFont.truetype("malgun.ttf", font_size)
            except:
                # 기본 폰트 사용
                font = ImageFont.load_default()
    except:
        font = ImageFont.load_default()
    
    # 텍스트 위치 계산 (중앙 정렬)
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    x = (size[0] - text_width) // 2
    y = (size[1] - text_height) // 2
    
    # 텍스트 그리기
    draw.text((x, y), text, fill=text_color, font=font)
    
    # 파일명에서 확장자 추출
    file_ext = filename.split('.')[-1].lower()
    
    # 이미지 저장
    if file_ext == 'png':
        img.save(filename, 'PNG')
    elif file_ext in ['jpg', 'jpeg']:
        img.save(filename, 'JPEG', quality=85)
    elif file_ext == 'gif':
        img.save(filename, 'GIF')
    else:
        # 기본적으로 PNG로 저장
        img.save(filename, 'PNG')

def generate_all_sample_images():
    """엑셀 샘플 데이터에 맞는 모든 이미지 생성"""
    
    # uploads 폴더 생성
    upload_dir = 'static/uploads'
    os.makedirs(upload_dir, exist_ok=True)
    
    # 샘플 데이터의 이미지 파일명들
    image_files = [
        # 제품 이미지들 (컬럼 2)
        ('product1.jpg', '제품A'),
        ('product2.jpg', '제품B'),
        ('product3.jpg', '제품C'),
        ('product4.jpg', '제품D'),
        ('product5.jpg', '제품E'),
        ('service1.jpg', '서비스A'),
        ('service2.jpg', '서비스B'),
        ('tool1.jpg', '도구A'),
        ('tool2.jpg', '도구B'),
        ('solution1.jpg', '솔루션A'),
        
        # 상세 이미지들 (컬럼 3)
        ('detail1.png', '상세정보1'),
        ('detail2.png', '상세정보2'),
        ('detail3.png', '상세정보3'),
        ('detail4.png', '상세정보4'),
        ('detail5.png', '상세정보5'),
        ('info1.png', '정보1'),
        ('info2.png', '정보2'),
        ('manual1.png', '매뉴얼1'),
        ('manual2.png', '매뉴얼2'),
        ('guide1.png', '가이드1')
    ]
    
    print("Creating sample images...")
    
    for filename, text in image_files:
        filepath = os.path.join(upload_dir, filename)
        
        # 이미지 타입에 따라 다른 스타일 적용
        if 'product' in filename or 'service' in filename or 'tool' in filename or 'solution' in filename:
            # 제품/서비스 이미지는 더 큰 사이즈
            size = (500, 400)
            bg_color = (random.randint(220, 255), random.randint(220, 255), random.randint(180, 220))
        else:
            # 상세/정보 이미지는 작은 사이즈
            size = (300, 200)
            bg_color = (random.randint(180, 220), random.randint(220, 255), random.randint(220, 255))
        
        create_sample_image(filepath, text, size, bg_color)
        print(f"Generated: {filename} ({text})")
    
    print(f"\nTotal {len(image_files)} sample images created!")
    print(f"Location: {os.path.abspath(upload_dir)}")

if __name__ == "__main__":
    generate_all_sample_images()