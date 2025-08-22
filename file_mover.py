# import os

# BASE_DIR = os.path.dirname(__file__)
# TARGET_FILE = ''

# def file_mover():
    
#     if not os.path.isdir("빈칸 입력"):
#         print(f"오류: 파일이 존재하지 않습니다.")
#         return None

#     target_file = os.path.join(BASE_DIR, TARET_DIR)

#     versions = []
#     for root, dirs, files in os.walk(RESOURCES_DIR):
#         comparison_csv_file = os.path.join(root, csv_file)
#         if csv_checker(target_csv_file, comparison_csv_file):
#             versions.append(os.path.basename(root))

#     return versions

import shutil
from pathlib import Path

# --- 설정 ---
# 1. 원본 폴더들이 있는 상위의 소스 디렉토리 경로를 지정하세요.
#    Path(".")는 스크립트를 실행하는 현재 폴더를 의미합니다.
SOURCE_DIR = Path("./")  # 예시: A와 D가 들어있는 ./source 폴더

# 2. 복사한 결과물을 저장할 목적지 디렉토리 경로를 지정하세요.
DEST_DIR = Path("./destination")  # 예시: ./destination 폴더

# 3. 복사하고 싶은 하위 디렉토리의 정확한 이름을 지정하세요.
SUBDIR_TO_COPY = "var"
# ------------


def copy_specific_subdirs(source_base: Path, dest_base: Path, subdir_name: str):
    """
    소스 디렉토리 아래의 각 폴더에서 특정 이름을 가진 하위 디렉토리를 찾아
    목적지 디렉토리로 구조를 유지하며 복사합니다.
    """

    # 1. 소스 디렉토리가 존재하는지 확인합니다.
    if not source_base.is_dir():
        print(f"오류: 소스 디렉토리 '{source_base}'를 찾을 수 없습니다. 작업을 중단합니다.")
        return

    print(f"소스 디렉토리: '{source_base}'")
    print(f"목적지 디렉토리: '{dest_base}'")
    print(f"복사할 하위 폴더 이름: '{subdir_name}'")
    print("-" * 40)

    # 2. 소스 디렉토리 안에 있는 모든 항목(A, D 등)을 순회합니다.
    for parent_dir in source_base.iterdir():
        # 순회 대상이 폴더가 아니면 건너뜁니다.
        if not parent_dir.is_dir():
            continue

        print(f"확인 중인 상위 폴더: '{parent_dir.name}'")

        # 3. 우리가 찾는 하위 폴더(B)의 전체 경로를 만듭니다.
        source_subdir = parent_dir / subdir_name  # 예: source/A/B

        # 4. 이 하위 폴더가 실제로 존재하는지 확인합니다.
        if source_subdir.is_dir():
            print(f"  -> 찾음: '{source_subdir}'")

            # 5. 목적지에 복사될 최종 경로를 만듭니다. (구조 유지)
            dest_subdir = dest_base / parent_dir.name / subdir_name # 예: destination/A/B

            # 6. 디렉토리 전체를 복사합니다.
            try:
                # shutil.copytree는 디렉토리와 그 안의 모든 내용을 재귀적으로 복사합니다.
                # dirs_exist_ok=True 옵션은 목적지 폴더가 이미 있어도 덮어쓰며 진행하게 해줍니다. (Python 3.8+ 이상)
                shutil.copytree(source_subdir, dest_subdir, dirs_exist_ok=True)
                print(f"  -> 복사 완료: '{dest_subdir}'")

            except Exception as e:
                print(f"  -> 오류: 복사 중 오류가 발생했습니다. ({e})")
        else:
            print(f"  -> '{subdir_name}' 폴더를 찾을 수 없어 건너뜁니다.")
        
        print("-" * 40)


if __name__ == "__main__":
    print("선택적 하위 디렉토리 복사 작업을 시작합니다...")
    copy_specific_subdirs(SOURCE_DIR, DEST_DIR, SUBDIR_TO_COPY)
    print("작업을 완료했습니다.")