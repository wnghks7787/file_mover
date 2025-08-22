import shutil
from pathlib import Path

# --- 설정 ---
# 1. 작업을 시작할 최상위 디렉토리 경로를 지정하세요.
BASE_DIR = Path("./destination")

# 2. 내용 수정을 원하는 파일의 상위 폴더 이름을 지정하세요.
TARGET_SUBDIR = "root"

# 3. 내용 수정을 원하는 파일의 이름을 지정하세요.
TARGET_FILENAME = "html.html"

# 4. 파일 내용을 자를 기준이 되는 문자열(중단 표시)을 지정하세요.
#    이 문자열이 포함된 줄까지 남기고 그 아래는 모두 삭제됩니다.
CUTOFF_MARKER = "</head>"

# 5. 원본 파일을 수정하기 전 백업 파일(.bak)을 만들지 여부를 결정합니다. (True 권장)
CREATE_BACKUPS = False
# ------------


def process_file(file_path: Path):
    """파일 하나를 읽고, 내용을 자르고, 다시 저장하는 작업을 처리합니다."""
    print(f"  -> 처리 중인 파일: '{file_path}'")

    # 1. (선택 사항) 원본 파일 백업
    if CREATE_BACKUPS:
        backup_path = file_path.with_suffix(file_path.suffix + ".bak")
        shutil.copy2(file_path, backup_path)
        print(f"  -> 백업 파일 생성: '{backup_path}'")

    # 2. 파일 내용 전체를 한 줄씩 리스트로 읽어들입니다.
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
    except Exception as e:
        print(f"  -> 오류: 파일을 읽는 중 문제가 발생했습니다. ({e})")
        return

    # 3. 중단 표시(CUTOFF_MARKER)가 있는 줄의 위치를 찾습니다.
    cutoff_index = -1
    for i, line in enumerate(lines):
        if CUTOFF_MARKER in line:
            cutoff_index = i
            break  # 첫 번째로 발견되면 검색 중단

    # 4. 중단 표시를 찾았는지 여부에 따라 처리합니다.
    if cutoff_index != -1:
        # 처음부터 중단 표시가 있는 줄까지의 내용만 선택
        content_to_keep = lines[:cutoff_index + 1]
        
        # 5. 잘라낸 내용으로 원래 파일을 덮어씁니다.
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.writelines(content_to_keep)
            print(f"  -> 성공: 파일 내용을 '{CUTOFF_MARKER}' 줄까지 잘랐습니다.")
        except Exception as e:
            print(f"  -> 오류: 파일을 쓰는 중 문제가 발생했습니다. ({e})")
    else:
        # 파일에 중단 표시가 없는 경우
        print(f"  -> 경고: 파일에서 중단 표시('{CUTOFF_MARKER}')를 찾지 못해 수정하지 않았습니다.")


def main():
    """메인 실행 함수"""
    print("파일 내용 수정 작업을 시작합니다...")
    print("-" * 40)

    # Path.rglob()을 사용하여 하위 폴더들을 재귀적으로 탐색하며
    # 'B/test.txt' 패턴과 일치하는 모든 파일을 찾습니다.
    target_pattern = f"**/{TARGET_SUBDIR}/{TARGET_FILENAME}"
    target_files = list(BASE_DIR.rglob(target_pattern))

    if not target_files:
        print("수정할 대상 파일을 찾지 못했습니다. 경로와 파일/폴더 이름을 확인하세요.")
        return

    print(f"총 {len(target_files)}개의 대상 파일을 찾았습니다.")
    for file_path in target_files:
        print("-" * 40)
        process_file(file_path)

    print("-" * 40)
    print("모든 작업을 완료했습니다.")


if __name__ == "__main__":
    main()