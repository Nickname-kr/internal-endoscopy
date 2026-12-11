# internal-endoscopy

일상 속 이해하기 어려운 말과 행동을 여러 관점으로 살펴보는 가상 학회 Streamlit 웹앱입니다.

## 실행

Python 3.10 이상 환경에서 압축을 풀고 프로젝트 폴더에서 실행합니다.

```sh
python -m pip install -r requirements.txt
python -m streamlit run main.py
```

브라우저에서 http://localhost:8501 을 엽니다. 기록은 접속 세션에 보관되며, 보존하려면 기록 화면에서 Markdown 파일로 내려받으세요. 외부 API 키와 데이터베이스는 필요하지 않습니다.

## GitHub에서 배포

1. GitHub에 `internal-endoscopy` 저장소를 만들고 이 폴더의 파일을 저장소 루트에 올립니다.
2. [Streamlit Community Cloud](https://share.streamlit.io/)에서 앱을 만들고 해당 GitHub 저장소를 선택합니다.
3. 기본 브랜치가 `main`이라면 브랜치에 `main`, Main file path에 `main.py`를 입력하고 배포합니다.
4. 배포된 Streamlit 주소를 친구들과 공유합니다.

GitHub 저장소에는 소스 코드가 표시되고, Python 앱은 Streamlit Community Cloud에서 실행됩니다.
