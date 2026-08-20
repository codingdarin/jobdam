/**
 * 한국 행정구역 데이터 (시/도 → 시/군/구)
 * 주요 도시 및 지역의 대표 좌표 포함
 */

export const REGIONS = {
  '서울': {
    name: '서울특별시',
    coords: { lat: 37.5665, lng: 126.9780 },
    districts: [
      { name: '강남구', coords: { lat: 37.5172, lng: 127.0473 } },
      { name: '강동구', coords: { lat: 37.5301, lng: 127.1238 } },
      { name: '강북구', coords: { lat: 37.6398, lng: 127.0256 } },
      { name: '강서구', coords: { lat: 37.5509, lng: 126.8495 } },
      { name: '관악구', coords: { lat: 37.4784, lng: 126.9516 } },
      { name: '광진구', coords: { lat: 37.5384, lng: 127.0822 } },
      { name: '구로구', coords: { lat: 37.4954, lng: 126.8874 } },
      { name: '금천구', coords: { lat: 37.4519, lng: 126.9018 } },
      { name: '노원구', coords: { lat: 37.6542, lng: 127.0568 } },
      { name: '도봉구', coords: { lat: 37.6688, lng: 127.0471 } },
      { name: '동대문구', coords: { lat: 37.5744, lng: 127.0396 } },
      { name: '동작구', coords: { lat: 37.5124, lng: 126.9393 } },
      { name: '마포구', coords: { lat: 37.5663, lng: 126.9019 } },
      { name: '서대문구', coords: { lat: 37.5791, lng: 126.9368 } },
      { name: '서초구', coords: { lat: 37.4837, lng: 127.0324 } },
      { name: '성동구', coords: { lat: 37.5634, lng: 127.0371 } },
      { name: '성북구', coords: { lat: 37.5894, lng: 127.0167 } },
      { name: '송파구', coords: { lat: 37.5145, lng: 127.1059 } },
      { name: '양천구', coords: { lat: 37.5170, lng: 126.8664 } },
      { name: '영등포구', coords: { lat: 37.5264, lng: 126.8962 } },
      { name: '용산구', coords: { lat: 37.5326, lng: 126.9905 } },
      { name: '은평구', coords: { lat: 37.6027, lng: 126.9291 } },
      { name: '종로구', coords: { lat: 37.5735, lng: 126.9788 } },
      { name: '중구', coords: { lat: 37.5641, lng: 126.9979 } },
      { name: '중랑구', coords: { lat: 37.6063, lng: 127.0925 } }
    ]
  },
  '부산': {
    name: '부산광역시',
    coords: { lat: 35.1796, lng: 129.0756 },
    districts: [
      { name: '강서구', coords: { lat: 35.2122, lng: 128.9801 } },
      { name: '금정구', coords: { lat: 35.2428, lng: 129.0927 } },
      { name: '기장군', coords: { lat: 35.2446, lng: 129.2224 } },
      { name: '남구', coords: { lat: 35.1364, lng: 129.0845 } },
      { name: '동구', coords: { lat: 35.1295, lng: 129.0454 } },
      { name: '동래구', coords: { lat: 35.2048, lng: 129.0837 } },
      { name: '부산진구', coords: { lat: 35.1629, lng: 129.0532 } },
      { name: '북구', coords: { lat: 35.1975, lng: 128.9896 } },
      { name: '사상구', coords: { lat: 35.1523, lng: 128.9910 } },
      { name: '사하구', coords: { lat: 35.1042, lng: 128.9743 } },
      { name: '서구', coords: { lat: 35.0979, lng: 129.0246 } },
      { name: '수영구', coords: { lat: 35.1454, lng: 129.1134 } },
      { name: '연제구', coords: { lat: 35.1761, lng: 129.0819 } },
      { name: '영도구', coords: { lat: 35.0913, lng: 129.0679 } },
      { name: '중구', coords: { lat: 35.1065, lng: 129.0322 } },
      { name: '해운대구', coords: { lat: 35.1631, lng: 129.1635 } }
    ]
  },
  '대구': {
    name: '대구광역시',
    coords: { lat: 35.8714, lng: 128.6014 },
    districts: [
      { name: '남구', coords: { lat: 35.8464, lng: 128.5974 } },
      { name: '달서구', coords: { lat: 35.8297, lng: 128.5326 } },
      { name: '달성군', coords: { lat: 35.7745, lng: 128.4312 } },
      { name: '동구', coords: { lat: 35.8868, lng: 128.6350 } },
      { name: '북구', coords: { lat: 35.8858, lng: 128.5829 } },
      { name: '서구', coords: { lat: 35.8718, lng: 128.5593 } },
      { name: '수성구', coords: { lat: 35.8581, lng: 128.6307 } },
      { name: '중구', coords: { lat: 35.8690, lng: 128.6060 } }
    ]
  },
  '인천': {
    name: '인천광역시',
    coords: { lat: 37.4563, lng: 126.7052 },
    districts: [
      { name: '강화군', coords: { lat: 37.7467, lng: 126.4881 } },
      { name: '계양구', coords: { lat: 37.5376, lng: 126.7376 } },
      { name: '남동구', coords: { lat: 37.4475, lng: 126.7314 } },
      { name: '동구', coords: { lat: 37.4738, lng: 126.6433 } },
      { name: '미추홀구', coords: { lat: 37.4634, lng: 126.6503 } },
      { name: '부평구', coords: { lat: 37.5070, lng: 126.7219 } },
      { name: '서구', coords: { lat: 37.5453, lng: 126.6761 } },
      { name: '연수구', coords: { lat: 37.4105, lng: 126.6784 } },
      { name: '옹진군', coords: { lat: 37.4464, lng: 126.6368 } },
      { name: '중구', coords: { lat: 37.4738, lng: 126.6214 } }
    ]
  },
  '광주': {
    name: '광주광역시',
    coords: { lat: 35.1595, lng: 126.8526 },
    districts: [
      { name: '광산구', coords: { lat: 35.1396, lng: 126.7935 } },
      { name: '남구', coords: { lat: 35.1327, lng: 126.9026 } },
      { name: '동구', coords: { lat: 35.1461, lng: 126.9232 } },
      { name: '북구', coords: { lat: 35.1741, lng: 126.9116 } },
      { name: '서구', coords: { lat: 35.1520, lng: 126.8896 } }
    ]
  },
  '대전': {
    name: '대전광역시',
    coords: { lat: 36.3504, lng: 127.3845 },
    districts: [
      { name: '대덕구', coords: { lat: 36.3469, lng: 127.4156 } },
      { name: '동구', coords: { lat: 36.3502, lng: 127.4548 } },
      { name: '서구', coords: { lat: 36.3552, lng: 127.3838 } },
      { name: '유성구', coords: { lat: 36.3621, lng: 127.3567 } },
      { name: '중구', coords: { lat: 36.3255, lng: 127.4210 } }
    ]
  },
  '울산': {
    name: '울산광역시',
    coords: { lat: 35.5384, lng: 129.3114 },
    districts: [
      { name: '남구', coords: { lat: 35.5439, lng: 129.3300 } },
      { name: '동구', coords: { lat: 35.5049, lng: 129.4162 } },
      { name: '북구', coords: { lat: 35.5826, lng: 129.3611 } },
      { name: '울주군', coords: { lat: 35.5224, lng: 129.1548 } },
      { name: '중구', coords: { lat: 35.5693, lng: 129.3326 } }
    ]
  },
  '세종': {
    name: '세종특별자치시',
    coords: { lat: 36.4800, lng: 127.2890 },
    districts: [
      { name: '전체', coords: { lat: 36.4800, lng: 127.2890 } }
    ]
  },
  '경기': {
    name: '경기도',
    coords: { lat: 37.4138, lng: 127.5183 },
    districts: [
      { name: '가평군', coords: { lat: 37.8314, lng: 127.5095 } },
      { name: '고양시 덕양구', coords: { lat: 37.6358, lng: 126.8328 } },
      { name: '고양시 일산동구', coords: { lat: 37.6588, lng: 126.7732 } },
      { name: '고양시 일산서구', coords: { lat: 37.6771, lng: 126.7684 } },
      { name: '과천시', coords: { lat: 37.4292, lng: 126.9873 } },
      { name: '광명시', coords: { lat: 37.4786, lng: 126.8644 } },
      { name: '광주시', coords: { lat: 37.4291, lng: 127.2551 } },
      { name: '구리시', coords: { lat: 37.5943, lng: 127.1296 } },
      { name: '군포시', coords: { lat: 37.3616, lng: 126.9352 } },
      { name: '김포시', coords: { lat: 37.6152, lng: 126.7157 } },
      { name: '남양주시', coords: { lat: 37.6364, lng: 127.2164 } },
      { name: '동두천시', coords: { lat: 37.9034, lng: 127.0605 } },
      { name: '부천시', coords: { lat: 37.5034, lng: 126.7660 } },
      { name: '성남시 분당구', coords: { lat: 37.3826, lng: 127.1219 } },
      { name: '성남시 수정구', coords: { lat: 37.4500, lng: 127.1469 } },
      { name: '성남시 중원구', coords: { lat: 37.4377, lng: 127.1543 } },
      { name: '수원시 권선구', coords: { lat: 37.2587, lng: 126.9729 } },
      { name: '수원시 영통구', coords: { lat: 37.2571, lng: 127.0718 } },
      { name: '수원시 장안구', coords: { lat: 37.3005, lng: 127.0096 } },
      { name: '수원시 팔달구', coords: { lat: 37.2797, lng: 127.0293 } },
      { name: '시흥시', coords: { lat: 37.3800, lng: 126.8028 } },
      { name: '안산시 단원구', coords: { lat: 37.3163, lng: 126.7938 } },
      { name: '안산시 상록구', coords: { lat: 37.2968, lng: 126.8309 } },
      { name: '안성시', coords: { lat: 37.0079, lng: 127.2797 } },
      { name: '안양시 동안구', coords: { lat: 37.3911, lng: 126.9512 } },
      { name: '안양시 만안구', coords: { lat: 37.3896, lng: 126.9176 } },
      { name: '양주시', coords: { lat: 37.7854, lng: 127.0456 } },
      { name: '양평군', coords: { lat: 37.4913, lng: 127.4874 } },
      { name: '여주시', coords: { lat: 37.2982, lng: 127.6377 } },
      { name: '연천군', coords: { lat: 38.0966, lng: 127.0749 } },
      { name: '오산시', coords: { lat: 37.1497, lng: 127.0773 } },
      { name: '용인시 기흥구', coords: { lat: 37.2759, lng: 127.1158 } },
      { name: '용인시 수지구', coords: { lat: 37.3219, lng: 127.0968 } },
      { name: '용인시 처인구', coords: { lat: 37.2345, lng: 127.2021 } },
      { name: '의왕시', coords: { lat: 37.3447, lng: 126.9683 } },
      { name: '의정부시', coords: { lat: 37.7381, lng: 127.0338 } },
      { name: '이천시', coords: { lat: 37.2720, lng: 127.4350 } },
      { name: '파주시', coords: { lat: 37.7599, lng: 126.7800 } },
      { name: '평택시', coords: { lat: 36.9921, lng: 127.1129 } },
      { name: '포천시', coords: { lat: 37.8948, lng: 127.2006 } },
      { name: '하남시', coords: { lat: 37.5390, lng: 127.2149 } },
      { name: '화성시', coords: { lat: 37.1990, lng: 126.8312 } }
    ]
  },
  '강원': {
    name: '강원도',
    coords: { lat: 37.8228, lng: 128.1555 },
    districts: [
      { name: '강릉시', coords: { lat: 37.7519, lng: 128.8761 } },
      { name: '고성군', coords: { lat: 38.3807, lng: 128.4681 } },
      { name: '동해시', coords: { lat: 37.5247, lng: 129.1144 } },
      { name: '삼척시', coords: { lat: 37.4500, lng: 129.1656 } },
      { name: '속초시', coords: { lat: 38.2070, lng: 128.5918 } },
      { name: '양구군', coords: { lat: 38.1098, lng: 127.9895 } },
      { name: '양양군', coords: { lat: 38.0755, lng: 128.6190 } },
      { name: '영월군', coords: { lat: 37.1836, lng: 128.4617 } },
      { name: '원주시', coords: { lat: 37.3422, lng: 127.9202 } },
      { name: '인제군', coords: { lat: 38.0695, lng: 128.1706 } },
      { name: '정선군', coords: { lat: 37.3806, lng: 128.6609 } },
      { name: '철원군', coords: { lat: 38.1467, lng: 127.3137 } },
      { name: '춘천시', coords: { lat: 37.8813, lng: 127.7298 } },
      { name: '태백시', coords: { lat: 37.1640, lng: 128.9856 } },
      { name: '평창군', coords: { lat: 37.3706, lng: 128.3900 } },
      { name: '홍천군', coords: { lat: 37.6970, lng: 127.8886 } },
      { name: '화천군', coords: { lat: 38.1064, lng: 127.7084 } },
      { name: '횡성군', coords: { lat: 37.4914, lng: 127.9846 } }
    ]
  },
  '충북': {
    name: '충청북도',
    coords: { lat: 36.8000, lng: 127.7000 },
    districts: [
      { name: '괴산군', coords: { lat: 36.8155, lng: 127.7872 } },
      { name: '단양군', coords: { lat: 36.9845, lng: 128.3656 } },
      { name: '보은군', coords: { lat: 36.4894, lng: 127.7294 } },
      { name: '영동군', coords: { lat: 36.1750, lng: 127.7835 } },
      { name: '옥천군', coords: { lat: 36.3015, lng: 127.5722 } },
      { name: '음성군', coords: { lat: 36.9402, lng: 127.6923 } },
      { name: '제천시', coords: { lat: 37.1326, lng: 128.1910 } },
      { name: '증평군', coords: { lat: 36.7851, lng: 127.5818 } },
      { name: '진천군', coords: { lat: 36.8551, lng: 127.4359 } },
      { name: '청주시 상당구', coords: { lat: 36.6358, lng: 127.4913 } },
      { name: '청주시 서원구', coords: { lat: 36.6379, lng: 127.4291 } },
      { name: '청주시 청원구', coords: { lat: 36.6436, lng: 127.4877 } },
      { name: '청주시 흥덕구', coords: { lat: 36.6428, lng: 127.4297 } },
      { name: '충주시', coords: { lat: 36.9910, lng: 127.9259 } }
    ]
  },
  '충남': {
    name: '충청남도',
    coords: { lat: 36.5184, lng: 126.8000 },
    districts: [
      { name: '계룡시', coords: { lat: 36.2743, lng: 127.2488 } },
      { name: '공주시', coords: { lat: 36.4465, lng: 127.1189 } },
      { name: '금산군', coords: { lat: 36.1089, lng: 127.4879 } },
      { name: '논산시', coords: { lat: 36.1869, lng: 127.0986 } },
      { name: '당진시', coords: { lat: 36.8927, lng: 126.6473 } },
      { name: '보령시', coords: { lat: 36.3334, lng: 126.6129 } },
      { name: '부여군', coords: { lat: 36.2756, lng: 126.9100 } },
      { name: '서산시', coords: { lat: 36.7848, lng: 126.4503 } },
      { name: '서천군', coords: { lat: 36.0806, lng: 126.6917 } },
      { name: '아산시', coords: { lat: 36.7836, lng: 127.0044 } },
      { name: '예산군', coords: { lat: 36.6829, lng: 126.8508 } },
      { name: '천안시 동남구', coords: { lat: 36.7752, lng: 127.1522 } },
      { name: '천안시 서북구', coords: { lat: 36.8151, lng: 127.1139 } },
      { name: '청양군', coords: { lat: 36.4593, lng: 126.8023 } },
      { name: '태안군', coords: { lat: 36.7456, lng: 126.2980 } },
      { name: '홍성군', coords: { lat: 36.6013, lng: 126.6648 } }
    ]
  },
  '전북': {
    name: '전북특별자치도',
    coords: { lat: 35.7175, lng: 127.1530 },
    districts: [
      { name: '고창군', coords: { lat: 35.4353, lng: 126.7020 } },
      { name: '군산시', coords: { lat: 35.9677, lng: 126.7369 } },
      { name: '김제시', coords: { lat: 35.8031, lng: 126.8809 } },
      { name: '남원시', coords: { lat: 35.4164, lng: 127.3903 } },
      { name: '무주군', coords: { lat: 36.0071, lng: 127.6605 } },
      { name: '부안군', coords: { lat: 35.7318, lng: 126.7338 } },
      { name: '순창군', coords: { lat: 35.3746, lng: 127.1377 } },
      { name: '완주군', coords: { lat: 35.9053, lng: 127.1642 } },
      { name: '익산시', coords: { lat: 35.9484, lng: 126.9575 } },
      { name: '임실군', coords: { lat: 35.6177, lng: 127.2902 } },
      { name: '장수군', coords: { lat: 35.6474, lng: 127.5211 } },
      { name: '전주시 덕진구', coords: { lat: 35.8494, lng: 127.1290 } },
      { name: '전주시 완산구', coords: { lat: 35.8122, lng: 127.1541 } },
      { name: '정읍시', coords: { lat: 35.5699, lng: 126.8560 } },
      { name: '진안군', coords: { lat: 35.7916, lng: 127.4245 } }
    ]
  },
  '전남': {
    name: '전라남도',
    coords: { lat: 34.8679, lng: 126.9910 },
    districts: [
      { name: '강진군', coords: { lat: 34.6420, lng: 126.7672 } },
      { name: '고흥군', coords: { lat: 34.6114, lng: 127.2754 } },
      { name: '곡성군', coords: { lat: 35.2818, lng: 127.2920 } },
      { name: '광양시', coords: { lat: 34.9406, lng: 127.6956 } },
      { name: '구례군', coords: { lat: 35.2023, lng: 127.4632 } },
      { name: '나주시', coords: { lat: 35.0160, lng: 126.7108 } },
      { name: '담양군', coords: { lat: 35.3208, lng: 126.9881 } },
      { name: '목포시', coords: { lat: 34.8118, lng: 126.3922 } },
      { name: '무안군', coords: { lat: 34.9904, lng: 126.4819 } },
      { name: '보성군', coords: { lat: 34.7714, lng: 127.0799 } },
      { name: '순천시', coords: { lat: 34.9506, lng: 127.4872 } },
      { name: '신안군', coords: { lat: 34.8268, lng: 126.1071 } },
      { name: '여수시', coords: { lat: 34.7604, lng: 127.6622 } },
      { name: '영광군', coords: { lat: 35.2772, lng: 126.5117 } },
      { name: '영암군', coords: { lat: 34.8003, lng: 126.6967 } },
      { name: '완도군', coords: { lat: 34.3110, lng: 126.7552 } },
      { name: '장성군', coords: { lat: 35.3018, lng: 126.7843 } },
      { name: '장흥군', coords: { lat: 34.6814, lng: 126.9066 } },
      { name: '진도군', coords: { lat: 34.4869, lng: 126.2632 } },
      { name: '함평군', coords: { lat: 35.0662, lng: 126.5158 } },
      { name: '해남군', coords: { lat: 34.5733, lng: 126.5989 } },
      { name: '화순군', coords: { lat: 35.0641, lng: 126.9865 } }
    ]
  },
  '경북': {
    name: '경상북도',
    coords: { lat: 36.4919, lng: 128.8889 },
    districts: [
      { name: '경산시', coords: { lat: 35.8252, lng: 128.7411 } },
      { name: '경주시', coords: { lat: 35.8562, lng: 129.2247 } },
      { name: '고령군', coords: { lat: 35.7274, lng: 128.2631 } },
      { name: '구미시', coords: { lat: 36.1195, lng: 128.3445 } },
      { name: '군위군', coords: { lat: 36.2428, lng: 128.5726 } },
      { name: '김천시', coords: { lat: 36.1400, lng: 128.1139 } },
      { name: '문경시', coords: { lat: 36.5868, lng: 128.1868 } },
      { name: '봉화군', coords: { lat: 36.8931, lng: 128.7324 } },
      { name: '상주시', coords: { lat: 36.4109, lng: 128.1587 } },
      { name: '성주군', coords: { lat: 35.9194, lng: 128.2828 } },
      { name: '안동시', coords: { lat: 36.5684, lng: 128.7294 } },
      { name: '영덕군', coords: { lat: 36.4150, lng: 129.3657 } },
      { name: '영양군', coords: { lat: 36.6666, lng: 129.1123 } },
      { name: '영주시', coords: { lat: 36.8056, lng: 128.6240 } },
      { name: '영천시', coords: { lat: 35.9733, lng: 128.9386 } },
      { name: '예천군', coords: { lat: 36.6575, lng: 128.4523 } },
      { name: '울릉군', coords: { lat: 37.4844, lng: 130.9056 } },
      { name: '울진군', coords: { lat: 36.9930, lng: 129.4003 } },
      { name: '의성군', coords: { lat: 36.3526, lng: 128.6969 } },
      { name: '청도군', coords: { lat: 35.6475, lng: 128.7364 } },
      { name: '청송군', coords: { lat: 36.4363, lng: 129.0569 } },
      { name: '칠곡군', coords: { lat: 36.0105, lng: 128.4019 } },
      { name: '포항시 남구', coords: { lat: 36.0190, lng: 129.3435 } },
      { name: '포항시 북구', coords: { lat: 36.0896, lng: 129.3611 } }
    ]
  },
  '경남': {
    name: '경상남도',
    coords: { lat: 35.4606, lng: 128.2132 },
    districts: [
      { name: '거제시', coords: { lat: 34.8806, lng: 128.6211 } },
      { name: '거창군', coords: { lat: 35.6869, lng: 127.9093 } },
      { name: '고성군', coords: { lat: 34.9733, lng: 128.3227 } },
      { name: '김해시', coords: { lat: 35.2285, lng: 128.8894 } },
      { name: '남해군', coords: { lat: 34.8376, lng: 127.8923 } },
      { name: '밀양시', coords: { lat: 35.5038, lng: 128.7462 } },
      { name: '사천시', coords: { lat: 35.0036, lng: 128.0642 } },
      { name: '산청군', coords: { lat: 35.4151, lng: 127.8735 } },
      { name: '양산시', coords: { lat: 35.3350, lng: 129.0374 } },
      { name: '의령군', coords: { lat: 35.3222, lng: 128.2618 } },
      { name: '진주시', coords: { lat: 35.1800, lng: 128.1076 } },
      { name: '창녕군', coords: { lat: 35.5444, lng: 128.4926 } },
      { name: '창원시 마산합포구', coords: { lat: 35.1333, lng: 128.5706 } },
      { name: '창원시 마산회원구', coords: { lat: 35.2127, lng: 128.5809 } },
      { name: '창원시 성산구', coords: { lat: 35.2186, lng: 128.6810 } },
      { name: '창원시 의창구', coords: { lat: 35.2532, lng: 128.6426 } },
      { name: '창원시 진해구', coords: { lat: 35.1333, lng: 128.7095 } },
      { name: '통영시', coords: { lat: 34.8544, lng: 128.4332 } },
      { name: '하동군', coords: { lat: 35.0675, lng: 127.7514 } },
      { name: '함안군', coords: { lat: 35.2722, lng: 128.4065 } },
      { name: '함양군', coords: { lat: 35.5204, lng: 127.7252 } },
      { name: '합천군', coords: { lat: 35.5664, lng: 128.1656 } }
    ]
  },
  '제주': {
    name: '제주특별자치도',
    coords: { lat: 33.4890, lng: 126.4983 },
    districts: [
      { name: '서귀포시', coords: { lat: 33.2541, lng: 126.5600 } },
      { name: '제주시', coords: { lat: 33.4996, lng: 126.5312 } }
    ]
  }
}

export const getRegionList = () => {
  return Object.keys(REGIONS).map(key => ({
    key,
    name: REGIONS[key].name,
    coords: REGIONS[key].coords
  }))
}

export const getDistrictList = (regionKey) => {
  return REGIONS[regionKey]?.districts || []
}
