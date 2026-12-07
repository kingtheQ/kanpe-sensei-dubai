# -*- coding: utf-8 -*-
# タスク148 友達からの手紙で使う「国の事実」。手紙には、ここにある事実だけを入れる(作らない)。
#
# 材料の範囲(指示書 §4-2): docs/sources.md ／ pm-kit/travel-safety-research-2026-11-29.md ／ pm-kit/fun-facts-seeds.md の確認A・B だけ。
#   ・pm-kit はリポジトリの外にあり、今回の作業環境には無かった(取得できていない)。そのため、写せたのは docs/sources.md の記述だけ。
#   ・docs/sources.md の「タスクNN」の節に書かれた事実と出典URLを、そのまま英語1文にした。今回は出典ページを開き直していない(再確認していない)。
#   ・確認レベル: A=公式(政府・空港・鉄道・市の公式ページ) ／ B=高信頼(複数の資料で一致・解説ページ)。C(体験談・二次情報だけ)・D(未確認)は入れていない。
#   ・値段・運賃・罰金・時刻・便名・店名・個人名は入れない。日本語は入れない(Worker は英語だけを受け付ける)。
# 手紙は「友達の町(A)」の事実を使う。FACTS[code] = {facts:[英文], src:[(確認レベル, 出典の節, URL)]}。
# 事実が1つも無い町(doh)は、手紙を作らずに友達の短い一言(afterE→bye)を手紙として届ける(letters.js の代替)。
FACTS = {
 'rvn': dict(facts=[
    "At Rovaniemi Airport there is a skylight, and a line that shows where the Arctic Circle is.",
    "Rovaniemi Airport has an airport bus called Airport Express."],
  src=[('A', 'タスク065', 'https://finavia.fi/sv/node/3012'), ('A', 'タスク065', 'https://finavia.fi/en/airports/rovaniemi/parking-access/public-transport')]),
 'ath': dict(facts=[
    "In Greece, the EU entry system takes your face photo and fingerprints at the border. It took the place of the passport stamp in April 2026.",
    "At Athens Airport, travelers take off their hats and sunglasses at passport control."],
  src=[('A', 'タスク090・091', 'https://www.mfa.gr/ireland/en/new-eu-digital-entryexit-system-takes-full-effect-on-the-10th-of-april-2026/'), ('A', 'タスク090・091', 'https://www.aia.gr/en/traveller/international-travellers')]),
 'rom': dict(facts=[
    "At Rome Termini station, the platform number shows on the board a little before the train leaves.",
    "Frecciarossa high-speed trains need a seat reservation, and Rome to Milan takes about three hours.",
    "There is no direct train from Rome to Zurich. You change trains in Milan."],
  src=[('B', 'タスク094', 'https://www.seat61.com/stations/rome-termini.htm'), ('B', 'タスク094', 'https://www.thetrainline.com/en-us/train-times/rome-to-zurich')]),
 'zur': dict(facts=[
    "In Zurich, you buy your ticket before you get on the tram.",
    "A direct ICE train goes from Zurich to Frankfurt in about four hours."],
  src=[('A', 'タスク123', 'https://www.zvv.ch/en/service/diverse-services/ticketkontrolle/kontrolle.html'), ('B', 'タスク099', '時刻表サイト2つ(Omio・Trainline)の一致')]),
 'fra': dict(facts=[
    "From Frankfurt, the ICE train goes to Brussels, and there you change to the Eurostar for London.",
    "In Frankfurt, apple wine is served in a special jug called a Bembel.",
    "Frankfurt has souvenir shops around the Romerberg square."],
  src=[('A', 'タスク097', 'https://www.deutschebahn.com/en/presse/press_releases/Record-ridership-on-the-ICE-to-Brussels-over-1-million-passengers-to-be-transported-this-year--9140558'),
       ('B', 'タスク097', 'https://www.glorious-food-glossary.com/cms/glossary/34-glossary-a/16483-apfelweinkrug.html'), ('A', 'タスク097', 'https://visitfrankfurt.travel/en/services/souvenirs')]),
 'lon': dict(facts=[
    "In London, you can pay for the Tube by tapping a contactless card or a phone. You tap in and you tap out.",
    "On the Tube escalators, people stand on the right."],
  src=[('A', 'タスク098', 'https://tfl.gov.uk/fares/how-to-pay-and-where-to-buy-tickets-and-oyster/pay-as-you-go/touching-in-and-out'), ('A', 'タスク123', 'https://tfl.gov.uk/travel-information/visiting-london/getting-around-london/top-travel-tips')]),
 'lis': dict(facts=[
    "From Lisbon Airport, you can take the metro red line from Aeroporto station.",
    "The Lisbon metro card can be recharged. You buy it from a machine at the station, one card for each person."],
  src=[('B', 'タスク099', 'https://www.airportsdata.net/airport-LIS-transportation/'), ('B', 'タスク099', 'https://www.lisbontourism.org/lisbon-airport-guide/')]),
 'nyc': dict(facts=[
    "At JFK Airport, the official taxi to Manhattan has a flat fare. The tolls and the tip are extra.",
    "A ride from someone who comes up to you at the airport is not allowed in New York. Take a taxi from the official line."],
  src=[('A', 'タスク100', 'https://www.jfkairport.com/transportation/taxi-service'), ('A', 'タスク123', 'https://nyc.gov/site/tlc/passengers/illegal-rides.page')]),
 'hon': dict(facts=[
    "A city bus called the W Line runs from Honolulu Airport to Waikiki.",
    "The Waikiki Trolley is a sightseeing bus where you can get on and off. It does not go to the airport.",
    "Honolulu's Skyline train has an airport station. It opened in October 2025.",
    "In Hawaii, you declare plants, animals and farm products. The form is handed out on the plane."],
  src=[('A', 'タスク101', 'https://airports.hawaii.gov/hnl/?p=4024'), ('A', 'タスク101', 'https://waikikitrolley.com/?lang=ja'), ('A', 'タスク101', 'honolulu.gov 交通局の案内'), ('A', 'タスク101', 'https://airports.hawaii.gov/hnl/?p=26')]),
 'syd': dict(facts=[
    "At Sydney Airport, SmartGate reads your passport at a kiosk first. Then the gate checks your face.",
    "In Australia, you declare all food, plants and wood products when you arrive.",
    "In Sydney, you can use an Opal card or a contactless card on the trains."],
  src=[('A', 'タスク102', 'https://www.abf.gov.au/entering-and-leaving-australia/smartgate/arrivals/overview'), ('A', 'タスク102', 'https://www.agriculture.gov.au/sites/default/files/documents/travelling-returning-australia-english.pdf'), ('A', 'タスク102', 'https://transportnsw.info/tickets-opal/opal/best-ways-to-pay')]),
 'sin': dict(facts=[
    "The SG Arrival Card for Singapore is free. You fill it in online in the three days before you arrive.",
    "You cannot bring chewing gum into Singapore, except special dental or medical gum.",
    "At Changi Airport, every visitor can use the automatic immigration gates without signing up first."],
  src=[('A', 'タスク103', 'https://www.ica.gov.sg/enter-transit-depart/entering-singapore/sg-arrival-card'), ('A', 'タスク103', 'https://www.customs.gov.sg/businesses/importing-goods/controlled-and-prohibited-goods-for-import/'), ('A', 'タスク103', 'https://www.ica.gov.sg/enter-depart/for-visitors/ACI')]),
 'bkk': dict(facts=[
    "Thailand's digital arrival card, called TDAC, is free. You can fill it in before you reach immigration.",
    "At Suvarnabhumi Airport, the official taxi stand is between Gate 4 and Gate 7, and a machine gives you a number slip.",
    "Suvarnabhumi Airport has an automated train that goes to the SAT-1 building."],
  src=[('A', 'タスク104', 'https://tdac.immigration.go.th/'), ('A', 'タスク104', 'https://suvarnabhumi.airportthai.co.th/service/transportation/detail/304'), ('A', 'タスク104', 'https://suvarnabhumi.airportthai.co.th/service/way-to-airport/detail/suvarnabhumi_airport_SAT-1')]),
}
# 転記できなかった町(理由つき)。報告に書く。
NONE = {
 'doh': 'docs/sources.md にドーハの町の事実が無い(ドーハ空港の案内URLと便の記述だけ。町の事実として使える裏取りが無い)。pm-kit も取得できなかった。→ 手紙は作らず、友達の短い一言で届ける。',
}
