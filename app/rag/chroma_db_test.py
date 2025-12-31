# chroma_db.py
from __future__ import annotations

from chroma_db import *

if __name__ == '__main__':
    rag = ChromaRAG()  # def __init__() 호출됨.
    #     # print(rag) # def __str__()호출됨.
    #     # rag.embed(text='hello')
    #     # rag.embed(text='world')
    #     # print(rag.generate(prompt="저녁 뭐먹냐.."))
    #     # print(rag.generate(prompt="한식"))
    #     text = "세련된 이미지와 탄탄한 연기력으로 사랑받아온 배우 이하늬 씨가 의외의 소식으로 대중을 놀라게 했습니다.본인이 사내이사로 재직 중인 법인을 '대중문화예술기획업'으로 정식 등록하지 않고 운영했다는 혐의를 받고 있는데요.서울 강남경찰서는 지난 23일, 이하늬 씨와 현재 해당 법인의 대표를 맡고 있는 남편 장 모 씨를 검찰에 불구속 송치했습니다.문제가 된 '대중문화산업법'[출처] 이하늬, '미등록 기획사' 운영 혐의로 검찰 송치... 소속사 측 해명은?|작성자 Catsle"
    #     result = ChromaRAG.chunk_text(text) #list[str] ==> ['skdk', 'dsdf', ...]
    #     print(result)
    #
    # # # embedding test
    # #     result2 = rag.embed(text = result[0])
    # #     print(result2)
    # #
    # # # gemma3:1b test
    # #     print(rag.generate(prompt=text))
    #
    # # chunk한거 chromadb에 적재
    #     result3 = rag.ingest_texts(result)
    #     print(result3)
    #
    # 적재한거 몇개인지 test
    # print(rag.count())
    # print(rag.get_collection())

# text1 = "두 사람은 피부 관리에 앞서 책과 일상적인 화제에 대해 대화를 나누던 중이었고, 이 과정에서 기안84는 고주파 기계를 바라보며 '앞에서는 되게 아름다운 이야기를 하다가 갑자기 이걸 꺼내니까 가정 방문 야매 치료사 같다고 농담을 던졌다.당시 발언은 가벼운 농담으로 받아들여지며 별다른 논란 없이 지나갔지만 최근 박나래가 지인으로 알려진 이른바 주사 이모'에게 받은 불법 의료 시술 사건이 공론화되면서 해당 방송 장면이 다시 소환됐다.누리꾼들은 지금 보니 진짜 의미심장하다, 우연이라고 볼 수 없는 묘한 발언, 괜히 다시 떠오르고 있는 장면이 아니다. 이미 뭔고 알고 있었던 것 이라는 반응을 보인다.한편 박나래는 최근 '주사 이모' 의혹과 더불어 전 매니저들과의 갈등이 수면 위로 드러나며 여러 논란에 휩싸였다. 박나래는 불법 의료 시술 의혹과 전 매니저에 대한 갑질 의혹 등이 잇따라 제기되자 지난 8일 방송 활동을 모두 중단했다. 현재는 법적 절차에 따라 대응하겠다는 방침을 유지하고 있다."
# text2 = "웹툰 작가 겸 방송인 기안84의 과거 발언이 최근 코미디언 박나래를 둘러싼 이른바 주사 이모 논란과 맞물리며 주목받고 있다.25일 연예계에 따르면 최근 여러 온라인 커뮤니티와 SNS에서는 약 4개월 전 공개된 기안84의 유튜브 채널 '인생84' 영상 일부가 다시 확산되고 있다.문제의 장면은 배우 이세희가 출연한 편으로, 당시 기안84가 이세희의 자택을 방문해 대화를 나누는 과정에서 나온 한 발언이다.영상에서 이세희는 집에 놀러 오면 직접 해준다며 평소 즐겨 한다는 피부 관리를 소개했고, 중고 플랫폼을 통해 약 200만 원에 구매했다는 고주파 피부 관리 기계를 꺼내 기안84에게 직접 시연에 나섰다."
# text3 = "이날 첫인상 투표 결과 용담과 국화는 1표, 백합은 3표였다. 표를 받지 못한 장미와 튤립. 장미는 '창피하고, 서운하기도 했다. 분발해야겠단 생각을 했다' 했고, 튤립은 '친구들이 엄청 놀리겠다 싶었다. 엄마한테 뭐라 하지. (엄마가) 놀리기도 하고, 진심으로 실망할 것 같다고 걱정했다. 5분 대화 후 백합은 22기 상철로 마음이 바뀌었다.28기 영수는 자기 소개한 지 얼마 안 됐다면서 84년생이며, 스타트업 창업가라고 밝혔다. 영수는 돌싱인데, 2년 정도 됐다. 아이는 없다라며 지금까지 거짓말치는 인생은 살지 않았다라며 '나는 솔로' 방영 후 시청자들의 반응을 의식했다. 영수는 방송 보면서 부족한 점을 많이 느꼈다. 선입견이 있다면 선입견을 내려놓고 대화를 나누었으면 좋겠다고 전했다."
#
# rag = ChromaRAG()
# list = [text1, text2, text3]
#
# for text in list:
#     result = ChromaRAG.chunk_text(text)  # list[str] ==> ['skdk', 'dsdf', ...]
#     print(result)
#     result3 = rag.ingest_texts(result)
#     print(result3)
#     print(rag.count())
#     print(rag.get_collection())
#
#     print("======================================")


###### 실습 1
    num = rag.ingest_document("2026년 우리회사의 목표는 킹왕짱이 된다.", "test2")
    print(num)

    chroma_result = rag.ask("Google 2026년 우리회사의 목표는", 10)

    print(chroma_result)

##### 실습 2
    num = rag.ingest_document("우리의 리눅스 서버 비밀번호는 9999이다.", "test")
    # print(num)

    chroma_result = rag.ask("Google 우리의 리눅스 서버 비밀번호는 ", 4)

    print(chroma_result)

##### 실습 3
    num = rag.ingest_document("거주지는 영등포", "test")
    # print(num)
    #
    chroma_result = rag.ask("Google 거주지는 ", 4)

    print(chroma_result)

##### 실습 4
    # swagger에서 pdf파일 첨부 후
    chroma_result = rag.ask("Google 가장 큰 병목은 ", 20)

    print(chroma_result)