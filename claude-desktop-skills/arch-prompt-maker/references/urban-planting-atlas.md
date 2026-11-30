# 도시 조경 식재 아틀라스 — 외부 실사화·조경 프롬프트용 (2026-11-23 학습)

근거: JOYCG「Urban Planting Atlas Photo Edition 03 — 도시 조경 식재 바이블 100」 PDF 128쪽 전수 판독
(식물 100종 × 식재 전경/전체 형태/디테일 3컷 + 그라스 높이 비교 + 공간 조합 18선).
원본 보관: AUSURA `AI-Sessions/raw/JOYCG_Urban_Planting_100.pdf`.

**언제 읽나:** 건물 외관·외부 공간·옥상·중정·가로·공원·야외 행사장 렌더를 실사화하거나 조경을 바꾸고 더할 때.
SKILL.md §9 '조경 사실성'의 일반 문구 대신, **장소·빛에 맞는 수종을 이름으로 지정**할 때 이 표를 쓴다.

> 주의: 이 책의 사진은 'AI 식물·경관 시각화'(저자 표기)다. **수종 모양·색·높이·조합 기준**으로만 쓰고,
> 시공 현장의 실제 모습 증거로 쓰지 않는다. 시공물(부스·현수막 등)은 `interior-prompt-maker/references/as-built-reality.md` 가 우선한다.

## 1. 사진에서 읽은 식재 규칙 (모든 컷 공통)

1. **층 구성**: 앞에서부터 낮은 그라스·지피(0.1~0.5m) → 숙근초·꽃(0.5~1.2m) → 키 큰 그라스·관목(1~2.5m) → 소교목·교목.
   보행로 쪽은 낮게, 벽·건물 쪽으로 높게. 벤치 앞은 낮추고 뒤를 높인다.
2. **한 종을 덩어리(드리프트)로 반복**한다. 한 포기씩 섞어 흩뿌리지 않는다. 3~5종 조합이 기본(공간 조합 18선 전부 3~4종).
3. **화단 가장자리**: 화강석 경계석(낮은 연석·각석 단), 자갈 멀칭, 나무껍질 멀칭, 큰 자연석 1~3개. 식물이 경계석 위로 조금 넘쳐 흐른다. 맨흙 노출은 거의 없다.
4. **빛에 맞는 수종 배치**: 수관 아래·북측·건물 그늘 = 옥잠화·고사리·사초·쥐손이풀·브루네라. 햇빛 드는 앞단 = 살비아·캣민트·에키네시아·루드베키아·블루페스큐.
5. **역광이 그라스를 살린다**: 억새·스위치그래스·몰리니아·헤어그래스 이삭은 뒤에서 오는 낮은 해에 밝게 빛나고 결이 보인다.
6. **수피가 보이는 나무는 줄기 주변을 비운다**: 소나무 붉은 수피, 리버버치 벗겨지는 수피, 배롱나무·노각나무 얼룩 수피는 줄기 아래를 낮은 지피로만 둔다.
7. **가로수는 같은 종을 일정 간격으로 반복**(느티나무·은행나무·메타세쿼이아·양버즘나무)하고 그 아래 띠 화단에 사초·리리오페를 길게 잇는다.
8. **계절을 한 장에 섞지 않는다**: 벚꽃(봄)과 은행 단풍(가을)과 억새 이삭(가을)을 같은 컷에 넣으면 실패다. 렌더의 계절 하나를 정하고 그 계절에 보이는 상태로 쓴다.
9. **사람 키(1.7m)로 높이를 검산**: 블루페스큐는 정강이, 살비아는 무릎~허벅지, 칼라마그로스티스는 가슴, 억새는 머리 위, 갈대는 사람보다 훨씬 위.

## 2. 수종표 (번호는 원본 P번호)

층: 교=교목·소교목, 관=관목·수벽, 숙=숙근초·꽃, 저=낮은 그라스·지피, 고=키 큰 그라스. 빛: 양=양지, 반=반그늘, 음=그늘.
계절 열은 가장 눈에 띄는 시기(일반 원예 지식, 지역·품종에 따라 다름).

| P | 이름 | 학명 | 층 | 높이/폭 m | 빛 | 계절 | 프롬프트 묘사(영문) |
|---|---|---|---|---|---|---|---|
| 01 | 단풍나무 | Acer palmatum | 교 | 4.6–7.6/3–7.6 | 반 | 여름녹·가을적 | layered horizontal branches, fine palmate leaves, airy canopy |
| 02 | 느티나무 | Zelkova serrata | 교 | 15–24/15–24 | 양 | 여름 | vase-shaped canopy arching over the sidewalk, flaking bark |
| 03 | 은행나무 | Ginkgo biloba | 교 | 15–24/9–12 | 양 | 가을 | fan-shaped leaves, whole canopy golden yellow, leaves on paving |
| 04 | 소나무 | Pinus densiflora | 교 | 12–18/12–18 | 양 | 사계 | red flaking upper bark, leaning trunk, horizontal tiered branches |
| 05 | 유럽서어나무 | Carpinus betulus | 교 | 12–18/9–12 | 양–반 | 여름 | fluted grey trunk, dense neat oval canopy |
| 06 | 유럽피나무 | Tilia cordata | 교 | 15–18/11–15 | 양–반 | 여름 | small heart leaves, dense rounded shade canopy |
| 07 | 나무수국 | Hydrangea paniculata | 관 | 2.4–7.6/1.8–7.6 | 양–반 | 여름말 | creamy white cone-shaped flower panicles |
| 08 | 떡갈잎수국 | Hydrangea quercifolia | 관 | 1.2–2.4/1.2–3 | 반 | 초여름 | large oak-like lobed leaves, white cone panicles |
| 09 | 일본조팝나무 | Spiraea japonica | 관 | 1.2–1.8/1.2–2.1 | 양 | 초여름 | low rounded mounds with flat pink flower clusters |
| 10 | 버지니아스위트스파이어 | Itea virginica | 관 | 1.2–2.4/0.9–1.8 | 양–반 | 초여름 | arching drooping white bottlebrush racemes |
| 11 | 흰말채나무 | Cornus alba | 관 | 2.4–3/1.5–3 | 양–반 | 겨울 | bare bright red upright stems |
| 12 | 유럽주목 | Taxus baccata | 관 | 9–18/4.6–7.6 | 양–음 | 사계 | clipped dark-green evergreen domes and hedges, red arils |
| 13 | 풍지초 | Hakonechloa macra | 저 | 0.3–0.45/0.3–0.6 | 반 | 여름 | cascading lime-green blades flowing one way over stone edges |
| 14 | 리리오페 무스카리 | Liriope muscari | 저 | 0.3–0.45/0.3–0.45 | 양–음 | 늦여름 | strap leaves with short violet flower spikes, edging band |
| 15 | 오시마사초 | Carex oshimensis | 저 | 0.3–0.45/0.3–0.43 | 반 | 사계 | fine arching variegated sedge tufts in repeated clumps |
| 16 | 칼라마그로스티스 | Calamagrostis × acutiflora | 고 | 0.9–1.5/0.3–0.6 | 양 | 여름–가을 | stiff upright narrow wheat-colored plumes, vertical accent |
| 17 | 스위치그래스 | Panicum virgatum | 고 | 0.9–2.1/0.6–0.9 | 양 | 늦여름–가을 | airy hazy pink-tan panicles glowing in backlight |
| 18 | 홍지네고사리 | Dryopteris erythrosora | 저 | 0.45–0.6/0.6–0.9 | 반–음 | 봄–여름 | copper-orange new fronds among green fern fronds |
| 19 | 옥잠화 | Hosta plantaginea | 숙 | 0.3–0.6/0.9–1.2 | 반–음 | 늦여름 | broad glossy ribbed leaves, white trumpet flowers |
| 20 | 큰뿌리쥐손이풀 | Geranium macrorrhizum | 숙 | 0.1–0.5/0.5–1 | 양–음 | 늦봄 | palmate leaf groundcover with small magenta flowers |
| 21 | 숙근살비아 | Salvia nemorosa | 숙 | 0.45–0.9/0.15–0.6 | 양 | 초여름 | dense violet-blue upright flower spikes in drifts |
| 22 | 루드베키아 풀기다 | Rudbeckia fulgida | 숙 | 0.6–0.9/0.3–0.6 | 양 | 늦여름 | golden-yellow daisies with dark brown centers |
| 23 | 에키네시아 | Echinacea purpurea | 숙 | 0.9–1.2/0.3–0.6 | 양 | 여름 | pink drooping petals around copper cone centers |
| 24 | 큰꿩의비름 | Hylotelephium spectabile | 숙 | 0.3–0.6/0.3–0.6 | 양 | 늦여름–가을 | succulent grey-green leaves, flat dusty-pink flower heads |
| 25 | 별목련 | Magnolia stellata | 교 | 4.6–6.2/3–4.6 | 양–반 | 이른봄 | bare branches covered with white strap-petal star flowers |
| 26 | 캐나다채진목 | Amelanchier canadensis | 교 | 4.6–7.6/4.6–6.1 | 양–반 | 봄 | multi-stem small tree with clouds of white blossoms |
| 27 | 리버버치 | Betula nigra | 교 | 9–21/12–18 | 양–반 | 사계 | multi-stem, peeling cinnamon-orange papery bark |
| 28 | 겹벚나무 칸잔 | Prunus serrulata 'Kanzan' | 교 | 4.6–7.6/4.6–7.6 | 양 | 봄 | heavy clusters of double pink blossoms, vase canopy |
| 29 | 스트로브잣나무 | Pinus strobus | 교 | 15–24/6–12 | 양–반 | 사계 | soft long blue-green needles, open layered crown |
| 30 | 미국박태기나무 | Cercis canadensis | 교 | 6–9/7.6–10.7 | 양–반 | 봄 | magenta-pink flowers along bare dark branches |
| 31 | 붉은병꽃나무 | Weigela florida | 관 | 1.8–3/2.7–3.7 | 양–반 | 늦봄 | arching branches with pink tubular flowers |
| 32 | 꽃댕강나무 | Abelia × grandiflora | 관 | 0.8–2.4/0.9–1.8 | 양–반 | 여름–가을 | glossy small leaves, white bells with red calyces |
| 33 | 라일락 | Syringa vulgaris | 관 | 2.4–4.9/1.8–3.7 | 양 | 봄 | lilac-purple cone flower clusters above eye level |
| 34 | 캣민트 | Nepeta × faassenii | 숙 | 0.45–0.6/0.6–0.9 | 양 | 초여름 | soft grey-green mounds with lavender-blue haze spilling over curbs |
| 35 | 추명국 | Eriocapitella hupehensis | 숙 | 0.45–0.76/0.3–0.46 | 양–반 | 늦여름–가을 | pink cup flowers with yellow centers on wiry stems |
| 36 | 시베리아붓꽃 | Iris sibirica | 숙 | 0.6–1.2/0.76–0.9 | 양–반 | 늦봄 | upright sword leaves, blue-violet iris flowers, moist edges |
| 37 | 블루페스큐 | Festuca glauca | 저 | 0.23–0.3/0.3–0.46 | 양 | 사계 | blue-grey hemispherical tufts on gravel mulch |
| 38 | 곰털페스큐 | Festuca gautieri | 저 | 0.1–0.5/0.1–0.5 | 양 | 사계 | bright green needle-fine cushion mounds between stones |
| 39 | 블루무어그래스 | Sesleria caerulea | 저 | 0.15–0.3/0.3–0.91 | 양–반 | 봄 | small tufts with short dark spikes, formal repetition |
| 40 | 프레리준그래스 | Koeleria macrantha | 저 | 0.15–0.60 | 양 | 초여름 | fine leaves with silvery flower spikes |
| 41 | 블루그라마 | Bouteloua gracilis | 저 | 0.15–0.61/0.46–0.61 | 양 | 여름 | eyelash-like one-sided seed heads at path edges |
| 42 | 버펄로그래스 | Bouteloua dactyloides | 저 | 0.1–0.2/0.15–0.3 | 양 | 여름 | sparse low creeping turf |
| 43 | 잔디 | Zoysia japonica | 저 | 예초 0.025–0.064 | 양 | 여름 | low dense mown Korean lawn, between stepping stones |
| 44 | 금잔디 | Zoysia matrella | 저 | 예초 0.013–0.025 | 양 | 여름 | fine-textured tight manicured lawn |
| 45 | 펜실베이니아사초 | Carex pensylvanica | 저 | 0.03–0.2/0.03–0.3 | 양–음 | 봄–여름 | soft loose sedge meadow under deciduous trees |
| 46 | 드워프세지 | Carex humilis | 저 | 0.10–0.30 | 양 | 사계 | small tidy tufts with gaps on dry edges |
| 47 | 일본사초 | Carex morrowii | 저 | 0.3–0.46/0.3–0.46 | 양–음 | 사계 | glossy arching dark sedge as narrow shady edging band |
| 48 | 그레이트우드러시 | Luzula sylvatica | 저 | 0.5–1/1–1.5 | 반–음 | 봄 | broad low rosettes, brown flower sprays above |
| 49 | 억새 | Miscanthus sinensis | 고 | 1.22–3.66/1.22–1.83 | 양–반 | 가을 | silvery feathery plumes bending in wind, backlit |
| 50 | 물억새 | Miscanthus sacchariflorus | 고 | 1.5–2.5/1–1.5 | 양 | 가을 | silver-white plumes along waterfront |
| 51 | 빅블루스템 | Andropogon gerardii | 고 | 1.5–2.5/1.5–2.5 | 양 | 가을 | copper-red stems with three-pronged seed heads |
| 52 | 인디언그래스 | Sorghastrum nutans | 고 | 1.52–2.13/0.3–0.61 | 양 | 가을 | golden-bronze plumes glowing in autumn sun |
| 53 | 프레리코드그래스 | Spartina pectinata | 고 | 1.22–2.13/1.22 | 양–반 | 여름 | long coarse arching leaves, wet planting beds |
| 54 | 키큰무어그래스 | Molinia caerulea subsp. arundinacea | 고 | 1–1.5/0.5–1 | 양–반 | 늦여름 | see-through tall flower stems above low leaf mound |
| 55 | 코리안페더리드그래스 | Calamagrostis brachytricha | 고 | 0.91–1.22/0.61–0.91 | 양–반 | 가을 | soft pinkish plumes fading to beige |
| 56 | 터프티드헤어그래스 | Deschampsia cespitosa | 고 | 0.51–0.91/0.3–0.61 | 양–반 | 초여름 | dense tuft with fine golden flower haze |
| 57 | 자이언트새커톤 | Sporobolus wrightii | 고 | 0.9–1.8/1.2–2 | 양 | 가을 | large fountain-shaped specimen clump |
| 58 | 갈대 | Phragmites australis | 고 | 2.5–4/2.5–4 | 양 | 가을 | tall straight reeds with purple-brown plumes at water |
| 59 | 리버오츠 | Chasmanthium latifolium | 고 | 0.61–1.52/0.3–0.76 | 반 | 여름–가을 | flat oat-like dangling seed heads |
| 60 | 이스턴가마그래스 | Tripsacum dactyloides | 고 | 1.22–1.83/0.61–1.22 | 양–반 | 여름 | broad corn-like leaves, big clumps |
| 61 | 유럽참나무 | Quercus robur | 교 | 12.19–21.34/동일 | 양 | 여름 | massive spreading oak on lawn, lobed leaves |
| 62 | 대왕참나무 | Quercus palustris | 교 | 15.24–21.34/12.19–18.29 | 양–반 | 가을 | pointed lobed leaves, red autumn canopy, layered branches |
| 63 | 양버즘나무 | Platanus × acerifolia | 교 | 21.34–30.48/18.29–22.86 | 양 | 사계 | camouflage peeling bark, avenue planting |
| 64 | 미국풍나무 | Liquidambar styraciflua | 교 | 18.29–30.48/12.19–15.24 | 양–반 | 가을 | star leaves turning red, spiky seed balls |
| 65 | 메타세쿼이아 | Metasequoia glyptostroboides | 교 | 18.9–30.48/4.57–7.62 | 양 | 여름–가을 | narrow conical feathery crowns repeated along a long axis |
| 66 | 낙우송 | Taxodium distichum | 교 | 15.24–21.34/6.1–9.14 | 양–반 | 여름 | feathery foliage, knees at waterline |
| 67 | 백합나무 | Liriodendron tulipifera | 교 | 24.38–36.58/9.14–18.29 | 양 | 여름 | tulip-shaped leaves, tall straight trunk |
| 68 | 산딸나무 | Cornus kousa | 교 | 6.1–9.14/4.57–9.14 | 양–반 | 초여름 | white four-bract flowers floating on tiered branches |
| 69 | 때죽나무 | Styrax japonicus | 교 | 6.1–9.14/6.1–9.14 | 양–반 | 늦봄 | hanging small white bell flowers |
| 70 | 이팝나무 | Chionanthus retusus | 교 | 3.05–9.14/3.05–9.14 | 양–반 | 늦봄 | canopy covered in fringe-like white flowers |
| 71 | 일본노각나무 | Stewartia pseudocamellia | 교 | 3.66–12.19/2.44–7.62 | 양–반 | 초여름 | mottled orange-grey bark, white camellia-like flowers |
| 72 | 배롱나무 | Lagerstroemia indica | 교 | 1.83–9.14/동일 | 양 | 한여름 | smooth tan mottled trunks, crinkled pink flower trusses |
| 73 | 곰솔 | Pinus thunbergii | 교 | 6.1–18.29/3.66–6.1 | 양 | 사계 | dark rough bark, stiff dark needles, bold windswept form |
| 74 | 계수나무 | Cercidiphyllum japonicum | 교 | 12.19–18.29/9.14–15.24 | 양–반 | 여름–가을 | round heart leaves, fine multi-stem branching |
| 75 | 설구화 | Viburnum plicatum | 관 | 2.44–4.57/3.05–5.49 | 양–반 | 늦봄 | white snowball flower clusters along branches |
| 76 | 유럽백당나무 | Viburnum opulus | 관 | 3.66–4.88/2.44–4.57 | 양–반 | 늦봄 | flat lacecap white flowers |
| 77 | 서양고광나무 | Philadelphus coronarius | 관 | 3.05–3.66/동일 | 양–반 | 초여름 | four-petal white flowers with yellow stamens |
| 78 | 개나리 | Forsythia koreana | 관 | 약 3 | 양–반 | 이른봄 | arching bare stems covered in yellow flowers |
| 79 | 좀작살나무 | Callicarpa dichotoma | 관 | 0.61–1.22/동일 | 양–반 | 가을 | clusters of glossy purple berries along stems |
| 80 | 왜성포더길라 | Fothergilla gardenii | 관 | 0.46–0.91/0.61–1.22 | 양–반 | 봄 | white bottlebrush flowers on small shrub |
| 81 | 검은아로니아 | Aronia melanocarpa | 관 | 0.91–3.05/0.91–1.83 | 양–반 | 가을 | red autumn leaves with black berries |
| 82 | 중국풍년화 | Hamamelis mollis | 관 | 3.05–4.72/3.05–4.57 | 양–반 | 겨울 | spidery yellow flowers on bare winter branches |
| 83 | 철쭉 | Rhododendron schlippenbachii | 관 | 1.83–2.44/동일 | 양–반 | 봄 | pale pink azalea flowers, leaves whorled at tips |
| 84 | 수국 | Hydrangea macrophylla | 관 | 0.91–1.83/동일 | 반–음 | 초여름 | round blue mophead flowers over broad leaves |
| 85 | 꽝꽝나무 | Ilex crenata | 관 | 1.52–3.05/1.52–2.44 | 양–반 | 사계 | small-leaf evergreen clipped into low hedges and balls |
| 86 | 동백나무 | Camellia japonica | 관 | 3.05–3.96/1.52–3.05 | 반 | 겨울–봄 | glossy dark leaves with red flowers |
| 87 | 솔잎금계국 | Coreopsis verticillata | 숙 | 0.76–0.91/0.43–0.61 | 양 | 여름 | thread-fine foliage with small yellow daisies |
| 88 | 서양톱풀 | Achillea millefolium | 숙 | 0.3–0.91/0.3–1.17 | 양 | 여름 | flat white umbels over feathery leaves |
| 89 | 러시안세이지 | Salvia yangii | 숙 | 0.61–1.22/동일 | 양 | 여름 | silver stems with pale blue-violet haze |
| 90 | 리아트리스 | Liatris spicata | 숙 | 0.91–1.83/0.08–0.46 | 양 | 여름 | purple bottlebrush spikes, vertical accent |
| 91 | 배초향 | Agastache rugosa | 숙 | 0.3–0.91/0.3–0.61 | 양 | 여름–가을 | lavender-purple spikes over toothed leaves |
| 92 | 중국노루오줌 | Astilbe chinensis | 숙 | 0.5–1/동일 | 반 | 여름 | feathery pink plumes in moist shade |
| 93 | 베르게니아 | Bergenia cordifolia | 숙 | 0.3–0.46/0.23–0.61 | 양–음 | 봄 | big leathery round leaves, pink flower stalks |
| 94 | 휴케라 상귀네아 | Heuchera sanguinea | 숙 | 0.3–0.48/0.23–0.76 | 양–반 | 초여름 | low leaf mounds with airy coral-red bells |
| 95 | 브루네라 | Brunnera macrophylla | 숙 | 0.3–0.46/0.46–0.76 | 반–음 | 봄 | heart leaves with tiny sky-blue flowers |
| 96 | 큰꽃에피메디움 | Epimedium grandiflorum | 숙 | 0.1–0.5/동일 | 반 | 봄 | spurred violet flowers over heart leaves |
| 97 | 둥굴레 | Polygonatum odoratum | 숙 | 0.5–1/0.1–0.5 | 반 | 봄 | arching stems with hanging white bells |
| 98 | 훤초 | Hemerocallis fulva | 숙 | 0.91–1.83/0.61–0.76 | 양–반 | 여름 | orange daylilies over strap leaves |
| 99 | 드럼스틱알리움 | Allium sphaerocephalon | 숙 | 0.5–1/0.1–0.5 | 양 | 여름 | wine-purple egg-shaped heads on thin stems among grasses |
| 100 | 뉴잉글랜드아스터 | Symphyotrichum novae-angliae | 숙 | 0.91–1.83/0.3–0.91 | 양–반 | 가을 | violet asters with yellow centers |

**한국 도시 맥락 기본 수종**(렌더가 한국 가로·아파트·오피스면 먼저 고른다): 느티나무·은행나무·소나무·이팝나무·메타세쿼이아·양버즘나무·단풍나무·산딸나무·배롱나무·곰솔 / 철쭉·꽝꽝나무·개나리·수국·조팝 / 리리오페(맥문동)·사초·옥잠화·억새·잔디.

## 3. 공간 조합 18선 (원본 L번호 — 그대로 프롬프트 레시피로 쓴다)

| L | 장소 | 수종(P) | 배치 원칙 |
|---|---|---|---|
| 01 | 서울 한옥 마당 | 단풍01·풍지초13·옥잠화19·홍지네고사리18 | 단풍 아래 넓은 옥잠화 잎과 가는 풍지초를 겹침, 디딤돌 |
| 02 | 도쿄 주택 정원 | 소나무04·떡갈잎수국08·오시마사초15·리리오페14 | 소나무 줄기 곁을 비우고 수국은 담장 앞으로 |
| 03 | 뉴욕 오피스 입구 | 서어나무05·나무수국07·칼라마그로스티스16·살비아21 | 수국은 습한 쪽, 살비아는 배수되는 보도 쪽, 석재 벤치 |
| 04 | 런던 그늘 중정 | 주목12·스위트스파이어10·쥐손이풀20·고사리18 | 주목 수벽 앞 습윤부에 고사리·스위트스파이어 |
| 05 | 뉴욕 수변 산책로 | 스위치그래스17·루드베키아22·에키네시아23 | 뒤 스위치그래스 사이로 꽃, 벤치 앞은 낮게 |
| 06 | 베를린 공원 | 피나무06·나무수국07·꿩의비름24·칼라마그로스티스16 | 피나무가 벤치 그늘, 햇빛 드는 앞단은 꽃 |
| 07 | 서울 가로 보도 | 느티나무02·리리오페14·오시마사초15 | 느티 가로수 아래 리리오페·사초 띠를 길게 |
| 08 | 도쿄 가을 가로 | 은행03·조팝09·꿩의비름24·칼라마그로스티스16 | 은행 그늘 바깥 햇빛 남는 보도 안쪽에 꽃, 화강석 화단 |
| 09 | 서울 주택 돌계단 | 별목련25·병꽃31·붓꽃36 | 봄 순서로 이어짐, 붓꽃은 촉촉한 낮은 단 |
| 10 | 뉴욕 공원 쉼터 | 리버버치27·박태기30·캣민트34·에키네시아23 | 버치는 습한 자리, 캣민트·에키네시아는 배수되는 단 |
| 11 | 도쿄 산책길 | 겹벚28·주목12·추명국35 | 봄 겹벚, 늦여름 추명국, 둥근 주목 덩어리 |
| 12 | 런던 벽돌 입면 | 라일락33·캣민트34·칼라마그로스티스16 | 라일락은 벽 앞, 캣민트와 이삭은 보도 쪽 |
| 13 | 뉴욕 주택 데크 | 스트로브잣29·채진목26·옥잠화19·쥐손이풀20 | 큰 소나무 아래 채진목, 데크 경계에 넓은 잎 |
| 14 | 서울 후퇴 화단 | 리버버치27·꽃댕강32·붓꽃36·흰말채11 | 밝은 수피 반복, 습윤부에 붓꽃·흰말채, 낮은 화강석 경계 |
| 15 | 서울 옥상 자갈정원 | 블루페스큐37·금계국87·살비아21·이팝70 | 페스큐를 자갈 앞단, 금계국·살비아 작은 무리 반복, 노출콘크리트 벽 |
| 16 | 뉴욕 초지 공원 | 블루그라마41·빅블루스템51·인디언그래스52·리아트리스90 | 길가 낮은 그라마 → 뒤로 높은 이삭 |
| 17 | 런던 벤치 뒤 | 페더리드55·몰리니아54·쥐손이풀20·톱풀88 | 앉은 시점에서 꽃대 너머로 벽돌이 비치게 띄워 심기 |
| 18 | 도쿄 가로 보도 | 일본사초47·꽝꽝85·느티02·때죽69 | 사초는 수관 아래, 낮게 전정한 꽝꽝은 보행 경계 |

## 4. 프롬프트에 넣는 법

- §9 일반 문구 뒤에 **수종 2~5개를 영문 묘사와 함께** 붙인다. 예(서울 오피스 가로, 초여름):
  `Planting: a row of mature Zelkova serrata street trees with vase-shaped canopies; beneath them a continuous edging band of Liriope muscari strap leaves and fine arching Carex sedge tufts; drifts of violet Salvia nemorosa spikes and stiff wheat-colored Calamagrostis plumes in low granite-curbed beds with bark mulch.`
- 렌더에 이미 있는 나무의 **위치·개수·수관 윤곽은 유지**(SKILL.md 잠금 규칙). 바꾸는 것은 잎·수피·화단 식재의 질감과 수종 묘사뿐이다. 사용자가 '조경 바꿔'라고 하면 그때만 수종을 교체한다.
- 계절 하나를 먼저 정하고 표의 '계절' 열에 맞는 수종만 꽃·단풍 상태로 쓴다. 맞지 않는 수종은 잎 상태로만 쓴다.
- 높이는 표 값으로 사람·벤치·난간과 대조한다. 렌더 나무가 표 범위보다 크게 벗어나면(예: 블루페스큐가 무릎 위) 그 수종이 아니다 — 다른 수종 이름을 쓴다.

## 5. 반려 점검 (외부 조경 실사화)

- 한 컷에 서로 다른 계절 상태(벚꽃+은행 단풍+억새 이삭)가 섞임 → 실패
- 화단을 한 포기씩 흩뿌린 모자이크로 채움(드리프트 없음) → 실패
- 화단 앞단에 키 큰 그라스, 뒤에 낮은 지피(층 역전) → 실패(벤치 뒤 '비치는 꽃대' L17 같은 의도된 경우만 예외)
- 그늘(수관 아래·북측)에 양지 꽃(살비아·에키네시아), 양지 자갈 앞단에 고사리·옥잠화 → 실패
- 수피가 특징인 나무(소나무·리버버치·배롱·노각) 줄기를 관목으로 가림 → 실패
- 같은 나무를 복제한 듯 동일한 수관 반복(가로수라도 크기·가지 차이 필요) → 실패
