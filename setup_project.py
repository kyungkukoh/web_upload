"""
프로젝트 초기 설정 스크립트
- 엑셀 템플릿 생성
- 샘플 데이터 생성
- 샘플 이미지 생성
"""

import os
import sys

def main():
    print("🚀 프로젝트 초기 설정을 시작합니다...\n")
    
    try:
        # 간단한 템플릿 생성 (라이브러리 의존성 없음)
        print("1️⃣ 템플릿 및 샘플 데이터 생성 중...")
        with open('create_simple_template.py', 'r', encoding='utf-8') as f:
            exec(f.read())
        print("✅ 템플릿 생성 완료\n")
        
        print("🎉 프로젝트 설정이 완료되었습니다!")
        print("\n📋 생성된 파일들:")
        print("  - template.csv (빈 템플릿)")
        print("  - sample_data.csv (샘플 데이터 포함)")
        print("  - static/uploads/ (더미 이미지 파일들)")
        
        print("\n🔧 사용 방법:")
        print("  1. 웹 애플리케이션 실행: python app.py")
        print("  2. 브라우저에서 http://localhost:5000 접속")
        print("  3. template.csv 파일을 엑셀로 열어서 데이터 입력")
        print("  4. 엑셀에서 .xlsx 형식으로 저장 후 '불러오기' 기능 사용")
        print("  5. static/uploads 폴더에 실제 이미지 파일들을 업로드하세요")
        
        print("\n⚠️  참고사항:")
        print("  - 엑셀 기능을 사용하려면: pip install openpyxl pandas")
        print("  - 이미지 생성 기능을 사용하려면: pip install Pillow")
        
    except Exception as e:
        print(f"❌ 오류 발생: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()