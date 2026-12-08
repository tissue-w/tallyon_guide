# tallyon_guide
TallyOn 당신의 목표형 가계부

GitHub Pages로 공개하는 Tallyon 안내 페이지입니다. 앱 소스는 여기 없습니다.

- 개인정보 처리방침: https://tissue-w.github.io/tallyon_guide/privacy/
- 공지사항: https://tissue-w.github.io/tallyon_guide/notices/ (앱이 읽을 원본: `notices/notices.json`)

## 처리방침 고치기

원문은 앱 저장소의 `lib/core/constants/privacy_policy.dart`(→ `docs/privacy_policy.md`)입니다.
앱 쪽 문서를 고친 뒤 이 저장소에서 다시 만듭니다.

```
python3 tools/build_privacy.py ../app_expense_tracker/docs/privacy_policy.md
```

## 공지사항

브랜치 규칙:

- `develop`: 개발 예정·준비 중인 업데이트 노트를 먼저 적는 곳. 공개 사이트(Pages)에는 나오지 않습니다.
  (저장소가 공개라 GitHub에서 브랜치를 열면 누구나 볼 수 있으니, 비밀은 적지 않습니다.)
- `main`: 실제로 앱에 배포된 내용만. GitHub Pages는 main만 게시합니다.
- 앱을 배포하면 해당 노트의 `type`을 `planned` → `update`로 바꾸고 날짜·버전을 확정한 뒤 develop을 main에 합칩니다.

`notices/notices.json` 형식(나중에 앱이 그대로 읽을 수 있게 고정, 바꿀 때는 `schema`를 올림):

```json
{
  "schema": 1,
  "notices": [
    {
      "id": "2027-01-release-1-0-0",
      "type": "update",
      "title": "Tallyon 1.0.0 출시",
      "body": "일반 글자만. 줄바꿈은 \n",
      "date": "2027-01-10",
      "version": "1.0.0",
      "popup": false
    }
  ]
}
```

| 필드 | 뜻 |
| --- | --- |
| `id` | 영어 소문자·숫자·하이픈 3~64자, 한 번 정하면 바꾸지 않음(앱이 '읽음' 표시에 씀) |
| `type` | `notice` 공지 / `update` 배포된 업데이트 / `planned` 개발 예정(develop에서만) |
| `title`·`body` | 제목 60자, 본문 2,000자 이하. HTML·마크다운 없이 일반 글자만 |
| `date` | YYYY-MM-DD |
| `version` | 관련 앱 버전(1.2.3) 또는 `null` |
| `popup` | 앱을 열 때 한 번 띄울지(나중에 앱 기능이 생기면 사용) |

고친 뒤 검사와 페이지 생성:

```
python3 tools/build_notices.py
```
