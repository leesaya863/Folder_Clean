import os
import shutil

# ==========================================
# 1. 형님, 여기 경로를 본인 컴퓨터에 맞게 수정하셔야 합니다!
# 보통 'C:\\Users\\(사용자명)\\Downloads' 입니다.
# ==========================================
target_dir = r"C:\Users\이사야\Downloads" 

# 2. 파일 분류 규칙 (필요하면 여기에 더 추가하십시오)
categories = {
    "이미지": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
    "문서": [".pdf", ".docx", ".doc", ".xlsx", ".xls", ".pptx", ".ppt", ".txt", ".hwp", ".hwpx", ".csv"],
    "압축파일": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "설치파일": [".exe", ".msi", ".iso"],
    "동영상": [".mp4", ".avi", ".mkv", ".mov"],
    "오디오": [".mp3", ".wav", ".aac"]
}

def clean_folder():
    # 경로가 실제로 있는지 확인
    if not os.path.exists(target_dir):
        print(f"형님! 경로를 찾을 수 없습니다: {target_dir}")
        print("경로 설정을 다시 확인해주십시오.")
        return

    print(f"--- '{target_dir}' 정리 작전을 시작합니다 ---")
    
    # 폴더 내의 모든 파일을 하나씩 확인
    for filename in os.listdir(target_dir):
        file_path = os.path.join(target_dir, filename)

        # 폴더는 건드리지 않고 '파일'만 옮깁니다
        if os.path.isdir(file_path):
            continue
            
        # 파일 확장자 추출 (소문자로 변환)
        _, ext = os.path.splitext(filename)
        ext = ext.lower()

        moved = False
        
        # 3. 규칙에 따라 파일 이동
        for category, extensions in categories.items():
            if ext in extensions:
                # 해당 카테고리 폴더 경로 생성 (예: Downloads/이미지)
                category_folder = os.path.join(target_dir, category)
                
                # 폴더가 없으면 생성
                if not os.path.exists(category_folder):
                    os.makedirs(category_folder)
                    print(f"  [생성] '{category}' 폴더가 없어서 새로 만들었습니다.")

                # 파일 이동 실행
                try:
                    shutil.move(file_path, os.path.join(category_folder, filename))
                    print(f"  [이동] {filename} -> {category}")
                    moved = True
                except Exception as e:
                    print(f"  [오류] {filename} 이동 실패: {e}")
                break # 이동했으면 다음 파일로 넘어감
        
        # (선택) 분류 규칙에 없는 파일은 '기타' 폴더로 보낼까요? 
        # 일단은 놔두겠습니다. 필요하면 말씀하십시오.

    print("--- 정리 작전 완료. 충성! ---")

if __name__ == "__main__":
    clean_folder()