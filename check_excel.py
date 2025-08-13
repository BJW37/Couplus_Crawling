#!/usr/bin/env python3
"""
Excel 파일 내용 확인 스크립트
"""

import pandas as pd
import os

def check_excel_files():
    """생성된 Excel 파일들의 내용을 확인합니다."""
    
    # 카테고리 데이터 파일 확인
    categories_file = './test_output/couplus_categories.xlsx'
    if os.path.exists(categories_file):
        print('📊 카테고리 데이터 파일 내용:')
        print('='*80)
        df = pd.read_excel(categories_file)
        print(f'총 {len(df)}개 행, {len(df.columns)}개 컬럼')
        print('\n컬럼명:')
        for i, col in enumerate(df.columns):
            print(f'{i+1}. {col}')
        print('\n처음 5개 행:')
        print(df.head())
        print('\n' + '='*80)
    else:
        print('❌ 카테고리 파일을 찾을 수 없습니다')

    # 세션 정보 파일 확인
    sessions_file = './test_output/couplus_sessions.xlsx'
    if os.path.exists(sessions_file):
        print('\n📋 세션 정보 파일 내용:')
        print('='*80)
        df_sessions = pd.read_excel(sessions_file)
        print(f'총 {len(df_sessions)}개 세션')
        print('\n컬럼명:')
        for i, col in enumerate(df_sessions.columns):
            print(f'{i+1}. {col}')
        print('\n세션 정보:')
        print(df_sessions)
        print('='*80)
    else:
        print('❌ 세션 파일을 찾을 수 없습니다')

if __name__ == "__main__":
    check_excel_files() 