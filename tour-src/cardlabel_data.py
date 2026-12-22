# -*- coding: utf-8 -*-
# タスク192: 単語カードは「初めての選択」だけ出し、文字は英語の短い単語にする。
#   ここに、カードを出す全215か所(各 *_data.py の cards=1 の番)について、
#     (1) 選択の「種類」(kind)  … 同じ種類の2回目以降の場面ではカードを出さない(cards.js が端末に「見た種類」を記録して判定する)
#     (2) 各選択肢の英語ラベル  … 1語、長くても2〜3語。答えの文(y/cue)そのものではなく、意味の見出しになる単語
#   を書く。台本(*_data.py)のカード文字(card=…)と答えの文(y)は変えない。
#   build.py が data.D に読み込む(apply)。ここに無いカードの番が1つでもあればビルドを止める(足し忘れ防止)。
# 書式: 「場面ID:番の番号 種類 | 選択肢キー=英語ラベル | …」。番の番号は台本の pairs の位置(0始まり)。
KINDS = {   # 種類の一覧(報告用の日本語の説明。画面には出さない)
    'seat':    '座席の希望を言う（窓側／通路側／いっしょ・となり）',
    'pay':     '支払い方法を選ぶ（カード／現金／M-Pesa）',
    'purpose': '旅の目的を答える（観光／世界一周／休暇／友だち）',
    'doc':     '書類・予約の見せ方を選ぶ（スマホ／紙／アプリ）',
    'help':    '手伝いを頼むか、自分でやるかを選ぶ',
    'status':  '状況を答える（見えた／まだ・どこ？／電波・列・知っている）',
    'declare': '持ち込み・液体・税関の「ある／ない」を答える',
    'carry':   '手荷物・身につけている物を答える（検査・持ち物）',
    'luggage': '荷物の置き場所を選ぶ（上の棚／足もと）',
    'order':   '注文するものを選ぶ（飲み物・食べ物）',
    'shop':    '買うもの・大きさ・色を選ぶ（買い物）',
    'price':   '値段の交渉・たずねる',
    'transit': '交通手段・切符・乗り場を選ぶ',
    'ask':     '何をたずねるかを選ぶ（質問）',
    'dine':    '食べる場所・食べ方を選ぶ（レストラン／部屋／ここで／持ち帰り）',
    'hotel':   'ホテルのサービス・部屋を選ぶ',
    'comfort': '快適さを頼む（空調・毛布・手袋）',
    'plan':    'どこへ行く・何をするかを選ぶ',
    'chat':    '雑談の返事を選ぶ（感想・体験・願い）',
    'time':    '時間・タイミングを選ぶ',
}
_RAW = """
sage_1:2 ask | start=Start | airline=Airline
sage_2:1 ask | diff=Difference | pop=Popular
sage_3:1 ask | dont=Confused | polite=Polite
hnd_checkin_ow:2 seat | window=Window | aisle=Aisle
hnd_checkin_star:2 seat | window=Window | aisle=Aisle
hnd_sec:2 declare | bottle=Bottle | none=No liquids
hnd_exit:2 purpose | world=World trip | vacation=Vacation
hnd_gate_ow:2 chat | quiet=Quiet | sleepy=Sleepy
hnd_gate_star:2 chat | quiet=Quiet | sleepy=Sleepy
hnd_board_ow:2 ask | length=Flight time | sleep=Sleep
hnd_board_star:2 ask | length=Flight time | sleep=Sleep
hnd_plane_ow:2 order | blanket=Blanket | water=Water
hnd_plane_star:2 order | blanket=Blanket | water=Water
hnd_return:3 chat | home=No thanks | son=His son
nbo_immig1:1 doc | phone=Phone | paper=Paper
nbo_immig2:0 purpose | tour=Tourist | world=World trip
nbo_bag1:3 help | no=No thanks | yes=Help me
nbo_bag2:0 declare | none=None | why=Why?
nbo_sim1:3 pay | card=Card | cash=Cash | mpesa=M-Pesa
nbo_sim2:2 status | four=Four bars | one=One bar
nbo_taxi1:2 pay | card=Card | cash=Cash
nbo_taxi2:3 comfort | on=Air-con | off=Window
nbo_market:3 price | cheaper=Cheaper | take=Buy it
nbo_ev_shop1:7 shop | basket=Basket | cloth=Cloth
nbo_safari:3 plan | photo=Photo | quiet=Quiet
nbo_java1:3 pay | card=Card | cash=Cash | mpesa=M-Pesa
nbo_java2:3 ask | try=Try it | nyama=What is it?
nbo_art1:2 order | juice=Juice | bread=Bread | both=Both
nbo_art2:3 chat | saw=Giraffe | lion=Lion
nbo_lounge1:2 ask | shower=Shower | boarding=Boarding
nbo_lounge2:2 chat | close=Up close | watched=Pictures
nbo_duty1:3 shop | gift=Gift | plain=Plain
nbo_duty2:3 shop | blue=Blue | red=Red | kikoi=Kikoi
nbo_checkin1:3 ask | time=Time | gate=Gate
nbo_checkin2:1 seat | together=Together | next=Next to
nbo_sec1:0 carry | laptop=Laptop | tablet=Tablet
nbo_sec2:1 ask | go=Go ahead | why=Why?
nbo_gate1:1 ask | right=Gate | doha=Doha
nbo_gate2:1 status | two=Group two | three=Group three
nbo_plane1:3 order | water=Water | juice=Juice | blanket=Water, blanket
nbo_plane2:1 order | chicken=Chicken | pasta=Pasta
doh_immig1:2 doc | phone=Phone | paper=Paper
doh_immig2:3 purpose | sight=Sightseeing | holiday=Holiday
doh_bag1:2 help | trolley=Trolley | no=No thanks
doh_bag2:0 help | tag=Name tag | together=Together
doh_sim1:2 pay | card=Card | cash=Cash
doh_sim2:0 status | net=Internet | map=Map
doh_taxi:2 pay | card=Card | cash=Cash
doh_metro:3 transit | day=Day pass | single=Single
doh_city_t2:2 doc | booking=Booking | map=Map
doh_city_t1:1 order | milk=Milk tea | mint=Mint tea | karak=Karak
doh_city_t3:3 plan | go=Go | wait=Wait
doh_city_h1:3 hotel | call=Wake-up call | no=No thanks
doh_city_h2:1 chat | very=Hungry | little=A little
doh_city_s1:3 shop | cardamom=Cardamom | mix=Rice mix
doh_city_s2:2 shop | light=Light | soft=Soft
doh_city_s3:2 price | twenty=Twenty | fifteen=Fifteen
doh_city_r1:2 order | fish=Fish | lamb=Lamb | hammour=Hammour
doh_city_r2:3 order | bread=Bread | dates=Dates
doh_city_r3:3 pay | card=Card | cash=Cash
doh_city_h3:3 plan | walk=Walk | dhow=Dhow
doh_city_h4:1 plan | walk=Walk | boat=Boat
doh_city_c1:1 plan | buildings=Buildings | boats=Boats
doh_city_c2:1 time | next=Next boat | now=Now
doh_city_c3:3 chat | fish=Fish | tea=Sweet tea | dates=Dates
doh_dep_checkin:3 seat | window=Window | aisle=Aisle
doh_dep_passport:2 chat | market=Market | sea=Sea
doh_dep_bear:1 plan | closer=Closer | back=Back
doh_dep_train:1 status | far=Far | unsure=Not sure
doh_dep_orchard:2 time | one=One hour | two=Two hours
doh_dep_lounge:3 carry | bag=In my bag | wear=Wearing
doh_dep_gate:2 ask | restroom=Restroom | water=Water
doh_dep_plane:2 purpose | world=World trip | holiday=Holiday
rvn_immig1:1 purpose | sight=Aurora | trip=World trip
rvn_immig2:1 doc | next=Ticket | phone=Phone
rvn_bag1:3 carry | boots=Boots | buy=Buy boots
rvn_bag2:1 carry | hat=Hat | cold=No hat
rvn_lobby1:3 ask | year=Every year | cross=Cross it
rvn_lobby2:3 plan | sky=Sky | camera=Photo
rvn_wifi1:3 status | connect=Connected | message=Message
rvn_wifi2:3 plan | hotel=Hotel | santa=Santa
rvn_bus1:1 transit | eight=Bus eight | express=Express
rvn_bus2:3 seat | seat=Sit here | window=Window
rvn_village1:1 plan | step=Step over | photo=Photo
rvn_village2:3 plan | mail=Postcard | santa=Santa
rvn_ev_shop2:1 shop | gloves=Gloves | hat=Hat
rvn_post1:3 ask | postmark=Stamp | christmas=Christmas
rvn_post2:3 chat | thank=Thanks | wish=Wish
rvn_santa1:3 chat | health=Health | safe=Safe trip
rvn_santa2:3 chat | lights=Aurora | promise=Promise
rvn_reindeer1:3 chat | sleigh=Never | ride=Ride
rvn_reindeer2:3 plan | tonight=Hotel | wait=Wait
rvn_hotel1:3 plan | window=Window | outside=Outside
rvn_hotel2:3 comfort | blanket=Blanket | gloves=Gloves
rvn_checkin1:3 carry | glass=No glass | gift=Gift
rvn_checkin2:1 seat | aisle=Aisle | window=Window
rvn_sec1:3 declare | bottle=Bottle | none=No liquids
rvn_sec2:3 carry | metal=Belt off | soft=No metal
rvn_shop1:1 shop | small=Small | reindeer=Reindeer
rvn_shop2:1 shop | cards=Cards | friend=Send
rvn_ahkio1:1 order | soup=Soup | what=Ingredients
rvn_ahkio2:1 order | meat=Try it | strong=Strong?
rvn_gate1:1 plan | board=Board | sit=Sit
rvn_gate2:1 ask | passport=Passport | seat=Seat
ath_immig1:2 purpose | sight=Sightseeing | world=World trip
ath_immig2:2 status | no=No | yes=Yes
ath_taxi1:0 transit | rank=Taxi rank | official=Official
ath_transit1:1 transit | air=Airport | cheap=Cheapest
ath_cafe1:1 dine | here=Eat here | go=Take away
ath_shop1:1 shop | fit=Fits | tight=Too tight
ath_hotel1:3 dine | rest=Restaurant | room=Room
ath_checkin1:2 seat | win=Window | aisle=Aisle
ath_depimmig1:1 help | prio=Priority | hurry=Hurry
ath_gate1:2 help | show=Show us | self=Myself
ath_cafe2:1 order | mous=Moussaka | salad=Salad
ath_cafe3:2 chat | try=Try some | thanks=No thanks
ath_cafe4:1 order | more=Coffee | bill=Bill
ath_hotel2:2 order | honey=Honey | plain=Plain
ath_hotel3:2 luggage | keep=Keep bags | take=Take bags
ath_transit2:2 help | card=Card | screen=Screen
ath_x_acro_ticket:2 ask | price=Price | long=How long
ath_x_acro_guard:2 plan | photo=Photo | later=Later
ath_x_acro_view:2 chat | love=Love it | scary=Scary
ath_x_museum_desk:2 plan | slow=Slowly | quick=Main things
ath_x_museum_cafe:2 order | lemon=Lemonade | coffee=Coffee
ath_x_plaka_walk:2 ask | straight=Straight | corner=Left turn
ath_x_anafi_cat:2 chat | pet=Pet him | look=Just look
ath_x_lyca_sunset:2 plan | yes=Photo | no=View only
ath_x_market_olive:2 shop | small=Small bag | big=Big bag
ath_x_market_fish:2 ask | names=Names | fav=Favorite
ath_x_mona_flea:2 price | offer=Offer | think=Think
ath_x_coffee_freddo:2 order | esp=Espresso | cap=Cappuccino
ath_x_hotel_roof:2 order | tea=Tea | lemon=Lemonade
fra_arr1:2 transit | exit=Exit | center=Travel center
fra_bakery1:2 order | coffee=Coffee | tea=Tea
fra_tram1:2 ask | map=Map | name=Landmark
fra_info1:2 doc | paper=Paper | app=App
fra_cafe1:2 plan | photo=Photo | look=Just look
fra_shop1:2 shop | small=Smaller | big=Bigger
fra_hotel1:3 dine | rest=Restaurant | room=Room
fra_dep_board1:2 status | yes=Found it | where=Where?
fra_dep_ticket1:2 seat | yes=Reserve | rack=Near bags
fra_dep_train1:2 luggage | up=Overhead | keep=Feet
hnl_form1:2 declare | no=None | yes=Some
hnl_bag1:2 help | cart=Cart | heavy=Heavy
hnl_lei1:2 shop | orchid=Orchid | plumeria=Plumeria
hnl_trolley1:2 transit | bus=Bus | shuttle=Shuttle
hnl_cafe1:2 time | morning=Tomorrow | today=Today
hnl_shop1:2 shop | smaller=Smaller | normal=Regular
hnl_hotel1:3 dine | rest=Restaurant | lanai=Lanai
hnl_dep_board1:2 status | line=Same line | status=Status
hnl_dep_ticket1:2 seat | window=Window | aisle=Aisle
hnl_dep_gate1:3 carry | yes=Phone, keys | no=Empty
syd_immig1:2 help | ok=No thanks | help=Help me
syd_immig2:2 purpose | holiday=Holiday | friend=Friend
syd_quarantine1:2 declare | persimmon=Persimmons | none=Chocolate
syd_train1:2 transit | card=Card | opal=Opal card
syd_cafe1:2 plan | manly=Manly | short=Short ride
syd_shop1:2 shop | koala=Koala | kangaroo=Kangaroo
syd_hotel1:2 hotel | view=View | quiet=Quiet
syd_dep_checkin1:2 seat | window=Window | aisle=Aisle
syd_dep_exit1:2 declare | yes=Yes | no=No
syd_dep_gate1:2 plan | eat=Eat | gate=Gate
sin_immig1:2 help | phone=Phone | help=Help me
sin_immig2:2 status | ready=Ready | bag=In my bag
sin_customs1:2 declare | none=No gum | have=Gum
sin_mrt1:2 transit | tap=Card | ezlink=EZ-Link
sin_hawker1:2 dine | here=Eat here | take=Take away
sin_street1:2 plan | merlion=Merlion | sands=Marina Bay
sin_hotel1:2 help | help=Help me | self=Myself
sin_ktv1:2 order | each=One each | share=Share
sin_hawker_laksa:2 order | more=More chilli | less=Less chilli
sin_hawker_kopi:2 order | kopi=Kopi | kopio=Kopi O
sin_hawker_tray:2 ask | see=I see it | where=Where?
sin_bay_pose:2 plan | drink=Drink | hold=Hold
sin_bay_night:2 plan | stay=Stay | walk=Walk across
sin_hotel_rooms:2 status | two=Skylight | three=Quietest
sin_hotel_fridge:2 order | juice=Juice | water=Water
sin_hotel_checkout:2 help | leave=Leave bags | take=Take them
sin_arr_tickets:2 shop | now=Tickets | later=Later
sin_x_supertree:2 plan | up=Go up | down=From below
sin_x_cloud:2 plan | close=Go close | back=Stay back
sin_x_rhapsody:2 plan | watch=Just watch | video=Video
sin_x_cable_ticket:2 transit | round=Round trip | one=One way
sin_x_cable_ride:2 plan | beach=Beach | look=Lookout
sin_x_sentosa_beach:2 plan | palawan=Bridge | tanjong=Quiet beach
sin_x_mrt_ride:2 chat | houses=Houses | laksa=Laksa
sin_x_katong:2 chat | pink=Pink | green=Green
sin_x_dep_butterfly:2 plan | still=Stand still | look=Look
sin_x_dep_jewel:2 plan | bottom=Bottom | bridge=Bridge
sin_dep_checkin1:2 doc | paper=Paper | phone=Phone
sin_dep_board1:2 plan | wait=Wait | shops=Shops
sin_dep_gate1:2 declare | yes=Yes | no=No
nyc_taxi_ride:2 pay | card=Card | cash=Cash
nyc_bagel:2 order | toasted=Toasted | fresh=Not toasted
nyc_pizza:2 order | plain=Plain | pepperoni=Pepperoni
nyc_hotel_edison:3 ask | shows=Shows | food=Food
nyc_hotel_breakfast:2 order | sunny=Sunny-side up | scrambled=Scrambled
nyc_hotel_checkout:3 hotel | leave=Leave bags | take=Take them
nyc_x_aladdin_lottery:3 plan | lottery=Lottery | box=Box office
nyc_x_aladdin_win:2 doc | passport=Passport | photo=Photo
nyc_x_gospel:3 plan | clap=Clap | listen=Listen
nyc_x_library_lions:3 plan | patience=Patience | fortitude=Fortitude
nyc_x_library_pooh:3 plan | tour=Tour | stay=Stay
nyc_x_liberty_ferry:3 seat | deck=Deck | window=Window
nyc_x_liberty_island:3 plan | walk=Walk around | museum=Museum
nyc_x_brooklyn_bridge:3 plan | go=Keep going | back=Turn back
nyc_x_night_skyline:3 plan | sit=Sit | walk=Walk
nyc_x_central_park:2 plan | bow=Bow Bridge | fountain=Fountain
nyc_x_whisper:3 chat | hello=Hello | secret=Best friend
hnl_malasada:2 order | plain=Plain | fill=Filled
hnl_poke:2 order | shoyu=Shoyu | spicy=Spicy
hnl_super_snorkel:2 shop | try=Try on | shoe=Shoe size
hnl_super_breakfast:2 shop | own=Own bag | bag=One bag
hnl_hotel_parking:2 hotel | valet=Valet | self=Self-park
hnl_hotel_checkout:2 doc | print=Printed | email=Email
hnl_x_arr_rental:2 plan | beach=Beach | town=Town
hnl_x_beach_relax:2 plan | relax=Relax | swim=Swim
hnl_x_snorkel:3 chat | look=From far | fish=Fish
hnl_x_shower:2 chat | turtle=Turtle | notyet=Not yet
hnl_x_beach_breakfast:2 dine | stay=Stay | move=Shade
hnl_x_duke:3 chat | yes=Someday | watch=Watch
hnl_x_sunset:2 chat | watch=Watch | eat=Eat
hnl_x_hula:2 chat | learn=Learn | lulu=Watch Lulu
hnl_x_diamond:2 status | yes=Big bottle | little=A little
hnl_x_hanauma:2 ask | shallow=Shallow | ask=Good spot
hnl_x_pearl:3 doc | yes=Reserved | no=No booking
hnl_x_dep_rental_return:2 help | again=Once more | paper=Paper
syd_cafe_coffee:2 order | long=Long black | piccolo=Piccolo
syd_cafe_pie:2 order | sauce=Sauce | plain=Plain
syd_shop_hat:2 shop | wide=Wide brim | bucket=Bucket hat
syd_shop_post:2 shop | one=One | few=A few
syd_hotel_breakfast:2 dine | try=Try it | jam=Jam
syd_hotel_checkout:2 help | leave=Leave bags | take=Take them
syd_x_arr_lounge:2 time | shower=Shower | coffee=Coffee
syd_x_wharf_tap:2 pay | phone=Phone | card=Card
syd_x_opera_tour:2 status | ok=Fine | slow=Slowly
syd_x_chair:2 plan | sit=Sit | stand=Stand
syd_x_manly:2 plan | stay=Deck | inside=Inside
syd_x_opera_night:2 chat | view=View | show=Show
syd_x_bridgewalk:2 plan | up=Tower | walk=Walk
syd_x_market:2 shop | gift=Gift | me=For me
syd_x_observatory:2 chat | look=Look | eyes=My eyes
syd_x_flags:2 status | strong=Flags | weak=Shallow
syd_x_coastwalk:2 status | yes=Have one | no=Need one
syd_x_chips:2 order | chicken=Chicken salt | salt=Salt
syd_x_dep_trs:2 doc | app=App code | help=Help
nyc_x_arr_welcome:3 transit | taxi=Taxi stand | train=Train
nyc_x_dep_group:2 ask | sit=Wait | ask=Which group
nyc_immig1:2 doc | paper=Ticket | phone=Phone
nyc_bag1:2 status | none=None | one=One missing
nyc_customs1:2 declare | sealed=Sealed | open=Opened
nyc_taxi1:2 transit | taxi=Taxi | train=Train
nyc_cafe1:2 plan | musical=Musical | play=Play
nyc_shop1:2 shop | smaller=Smaller | magnet=Magnet
nyc_hotel1:3 dine | rest=Restaurant | room=Room
nyc_dep_board1:2 status | yes=Found it | no=Not yet
nyc_dep_ticket1:2 doc | paper=Paper | phone=Phone
nyc_dep_gate1:2 declare | empty=Empty bottle | none=None
rom_bag1:2 status | see=Found it | where=Where?
rom_info1:0 transit | rank=Taxi rank | where=Where?
rom_taxi1:2 price | price=Fixed price | fixed=No surprises
rom_train1:1 ask | direct=Direct? | time=How long?
rom_cafe1:2 carry | have=Have it | hotel=At hotel
rom_shop1:1 shop | colo=Colosseum | mug=Mug
rom_hotel1:3 dine | dining=Dining room | room=Room
rom_dep_ticket1:2 ask | use=Use it? | seat=Seat
rom_dep_platform1:2 transit | zurich=Zurich | milan=Milan
rom_dep_train1:2 luggage | up=Overhead | help=Help me
rom_trat_1:1 order | carb=Carbonara | cacio=Cacio e pepe
rom_trat_neighbor:2 chat | first=First time | again=Came before
rom_trat_bill:1 order | sweet=Tiramisu | bill=Bill
rom_bar_standing:2 order | cream=Cream | plain=Plain
rom_bar_coperto:2 plan | sit=Sit | stand=Stand
rom_trevi_gelato:2 order | cone=Cone | cup=Cup
rom_colo_guide:2 chat | map=Have a map | photo=No photo
rom_hotel_breakfast:1 order | capp=Cappuccino | tea=Tea
rom_hotel_checkout:2 luggage | keep=Keep bags | take=Take bags
rom_metro_validate:2 ask | line=Change lines | tap=Tap card
rom_x_forum_view:2 plan | photo=Photo | look=Just look
rom_x_evening_walk:2 ask | fountain=Fountain | hotel=Hotel
rom_x_trevi_coin:3 plan | yes=Throw | later=Later
rom_x_ev_lulu_coin:3 chat | back=Come back | pasta=Pasta
rom_x_mouth_truth:3 chat | true=True | lie=Brave face
rom_x_underground:2 chat | see=I see it | where=Where?
rom_x_keyhole:2 plan | look=Look | lulu=Lulu first
rom_x_market_testaccio:1 order | cheese=Cheese | tomato=Tomato
rom_x_hotel_terrace:2 order | tea=Tea | no=Just look
zur_arr1:3 transit | stop=Tram stop | machine=Ticket machine
zur_locker1:2 shop | large=Large | medium=Medium
zur_tram1:2 doc | here=Machine | app=Phone
zur_info1:2 transit | exit=Exit | taxi=Taxi
zur_cafe1:3 declare | have=Bottle | none=None
zur_shop1:1 shop | milk=Milk | dark=Dark
zur_hotel1:3 hotel | call=Wake-up call | alarm=Alarm
zur_dep_board1:2 status | see=Found it | help=Help me
zur_dep_ticket1:2 seat | window=Window | aisle=Aisle
zur_dep_train1:2 luggage | rack=Rack | feet=Feet
zur_bahnhofstrasse:1 shop | simple=Simple | date=With date
zur_bahnhofstrasse_choc:2 shop | box=Box | bag=Bag
zur_fondue_1:1 order | classic=Classic | mild=Mild
zur_fondue_neighbor:2 chat | careful=Be careful | sing=Bad singer
zur_fondue_bill:2 pay | together=Together | separate=Separately
zur_tram_ticket:3 transit | single=Single | day=24 hours
zur_tram_lost:2 ask | next=Next stop | screen=How?
zur_hotel_breakfast:2 order | coffee=Coffee | tea=Tea
zur_hotel_checkout:2 luggage | bags=Keep bags | way=Way to station
zur_x_lindenhof:2 status | see=I see | where=Where?
zur_x_grossmunster:2 plan | climb=Climb | stay=Stay down
zur_x_fraumunster:2 chat | blue=Blue | green=Green
zur_x_altstadt_alley:2 plan | drink=Fill bottle | lulu=Lulu too
zur_x_lake_boat:2 seat | inside=Inside | deck=Deck
zur_x_lake_swim:1 order | choc=Hot chocolate | coffee=Coffee
zur_x_lindt_museum:2 plan | tour=Tour | shop=Shop
zur_x_ev_lulu_choc:3 shop | buy=Buy | later=Later
zur_x_market_cheese:2 shop | small=Small | more=Bigger
zur_x_hotel_night_quiet:3 chat | back=Came back | out=Going out
fra_bakery_2:2 order | plain=Plain | seeds=Seeds
fra_tram_ticket:3 transit | once=Single | many=Day ticket
fra_tram_lost:2 ask | repeat=Say again | button=Button?
fra_kleinmarkt_1:2 shop | apples=Apples | grapes=Grapes
fra_kleinmarkt_wurst:2 order | beef=Beef | pork=Pork
fra_kleinmarkt_cheese:3 shop | thin=Thin | thick=Thick
fra_sachs_apple:2 order | plain=Plain | mixed=Sparkling
fra_sachs_gruene:3 order | eggs=Eggs | beef=Beef
fra_sachs_neighbor:2 chat | like=I like it | shy=Shy
fra_sachs_bill:2 pay | card=Card | cash=Cash
fra_hotel_breakfast:2 order | boiled=Boiled | scrambled=Scrambled
fra_hotel_checkout:2 luggage | leave=Keep bags | take=Take bags
fra_x_roemer_square:3 help | photo=Photo please | selfie=Selfie
fra_x_ev_lulu_wurst:3 order | with=Mustard | without=No mustard
fra_x_eisernersteg:3 plan | locks=Locks | skyline=Buildings
fra_x_goethe_house:3 status | ok=Fine | slow=Slowly
fra_x_museum_embankment:3 plan | one=One museum | pass=Two days
fra_x_main_tower_ticket:3 time | now=Now | later=Sunset
fra_x_main_tower_deck:2 chat | towers=Towers | old=Old town
fra_x_hotel_night_skyline:2 chat | towers=Buildings | river=River
lon_arr1:2 transit | hotel=Underground | sign=Signs
lon_tube1:2 transit | touch=Touch in | out=Touch out
lon_info1:2 transit | taxi=Taxi | heathrow=Heathrow
lon_luggage1:2 ask | big=Big bags | safe=Safe?
lon_cafe1:2 plan | front=Front | back=Back
lon_shop1:2 price | howmuch=How much? | price=Price tag
lon_hotel1:2 ask | time=Time | where=Where
lon_tube_lost:2 help | sign=Sign | show=Show me
lon_info_rain:2 shop | umbrella=Umbrella | coat=Raincoat
lon_fish_chips:2 order | peas=Mushy peas | curry=Curry sauce
lon_pub_order:2 order | lemonade=Lemonade | juice=Orange juice
lon_kebab:2 order | garlic=Garlic | chilli=Chilli
lon_borough_cheese:2 shop | mild=Mild | strong=Strong
lon_leadenhall:2 plan | photo=Photo | walk=Walk
lon_hotel_breakfast:2 order | fried=Fried | scrambled=Scrambled
lon_hotel_checkout:2 hotel | bags=Leave bags | map=Map
lon_x_museum_ticket:2 carry | small=Small bag | cloak=Cloakroom
lon_x_museum_lost:2 ask | court=Great Court | exit=Exit
lon_x_big_ben:2 plan | photo=Photo | listen=Listen
lon_x_park_squirrel:3 plan | photo=Photo | sit=Bench
lon_x_tower_ravens:2 ask | legend=Legend | tour=Tour
lon_x_tower_bridge:2 ask | when=Since when | how=How
lon_x_taxi:3 pay | card=Card | round=Round up
lon_x_afternoon_tea:2 dine | jam=Jam first | cream=Cream first
lon_x_ev_lulu_bus:2 seat | front=Front | down=Downstairs
lon_x_hotel_night_tea:2 comfort | sugar=Sugar | biscuits=Biscuits
lon_dep_board1:2 ask | gate=Gate | wait=Wait
lon_dep_ticket1:2 ask | together=Together | ontime=On time
lon_dep_gate1:2 declare | bottle=Bottle | full=Full
lis_metro_card:2 transit | machine=Machine | window=Window
lis_nata:2 order | cinnamon=Cinnamon | sugar=Just sugar
lis_sardines:2 order | potatoes=Potatoes | salad=Salad
lis_market:2 dine | share=Share | wait=Wait
lis_tinned_fish:2 shop | sardines=Sardines | tuna=Tuna
lis_hotel_breakfast:2 dine | terrace=Terrace | inside=Inside
lis_hotel_checkout:2 hotel | leave=Leave bags | take=Take them
lis_x_tram_ticket:2 transit | ticket=Ticket | card=Card first
lis_x_tram_ride:2 plan | window=Window | sit=Sit
lis_x_view_luzia:2 plan | photo=Photo | view=View
lis_x_castle_peacock:3 plan | walls=Walls | watch=Birds
lis_x_fado_museum:3 plan | songs=Songs | history=History
lis_x_fado_house:2 seat | near=Near | back=Back
lis_x_belem_nata:3 dine | here=Eat here | box=Box
lis_x_belem_tower:2 plan | tower=Tower | monastery=Monastery
lis_x_river_bridge:3 transit | ferry=Ferry | here=Stay here
lis_x_river_ferry:2 seat | inside=Inside | deck=Deck
lis_x_ev_lulu_hill:2 transit | bench=Bench | tram=Tram
lis_x_arr_info:2 ask | tram=Tram | view=Viewpoints
lis_x_dep_taxfree:3 help | show=Show me | signs=Signs
lis_immig1:2 ask | where=Where | how=How
lis_immig2:1 purpose | tour=Tourist | world=World trip
lis_bag1:2 status | sure=Not sure | tag=Check tag
lis_metro1:2 help | show=Show us | self=Myself
lis_cafe1:2 pay | card=Card | cash=Cash
lis_shop1:3 shop | small=Smaller | cork=Cork
lis_hotel1:3 dine | rest=Restaurant | room=Room
lis_dep_checkin1:2 seat | win=Window | aisle=Aisle
lis_dep_exit1:2 time | time=Enough time | short=No time
lis_dep_gate1:2 ask | which=Which plane | stand=Stand?
bkk_immig1:2 ask | qr=QR code | slow=Slow net
bkk_immig2:2 ask | foreign=Foreign | faster=Faster
bkk_taxi1:2 transit | meter=Meter | nofixed=No fixed price
bkk_rail1:2 transit | rabbit=Rabbit card | machine=Machine
bkk_street1:2 transit | gate=Entrance | pay=Pay
bkk_cafe1:2 order | reco=Recommend | mild=Less spicy
bkk_hotel1:2 ask | cook=Cook? | market=Market
bkk_dep_tax1:2 ask | late=After check-in | money=Money
bkk_dep_checkin1:2 ask | bag=Bag | sat=SAT-1
bkk_dep_gate1:2 ask | haneda=Haneda | main=Main building
bkk_pier_arun:2 plan | climb=Climb | stay=Look from here
bkk_cafe_tomyum:2 order | little=A little spicy | thai=Thai spicy
bkk_cafe_curry:2 order | rice=Rice | noodles=Noodles
bkk_hotel_boat:2 plan | cook=Cook | fruit=Fruit
bkk_hotel_pool:2 plan | swim=Swim | chair=Relax
bkk_hotel_checkout:2 help | now=Leave now | bags=Keep bags
bkk_x_pho:2 plan | look=Look closely | photo=Photo
bkk_x_palace:2 status | have=I have them | buy=I need some
bkk_x_marble:2 plan | row=Buddhas | shade=Shade
bkk_x_chom_sunset:2 order | crab=Crab curry | tomyum=Tom yum
bkk_x_river_night:2 transit | car=App car | walk=Walk
bkk_x_massage_day:2 order | strong=Strong | soft=Softer
bkk_x_massage_night:2 order | stronger=Stronger | softer=Softer
bkk_x_gan_counter:2 transit | bus=Bus | no=No van
bkk_x_gan_change:2 ask | wait=Wait | ask=How long?
bkk_x_gan_temple:2 ask | know=My color | ask=Which color?
bkk_x_arr_grab:2 comfort | music=Music | quiet=Quiet
bkk_x_dep_ocean:2 plan | giants=Giants | gods=Gods
bkk_x_dep_farewell:2 chat | arun=River dinner | feet=Buddha's feet
bkk_x_pty_exchange:2 help | show=Passport | why=Why?
bkk_x_pty_tiger:2 plan | touch=Touch its back | stand=Just stand
bkk_x_pty_elephant:2 plan | dry=Stay dry | splash=Splash
bkk_x_pty_cafe:2 order | ice=With ice | noice=No ice
bkk_x_pty_larn:2 plan | swim=Swim | rest=Rest first
bkk_x_pty_truth:2 plan | inside=Walk inside | sea=Sea side
bkk_x_pty_sunset:2 plan | walk=Walk | sit=Sit and watch
bkk_arr_bus:2 ask | front=Front seats | any=Anywhere
"""
import teacher_data   # タスク208: 先生の場面の選択カード(30か所)
_RAW += '\n'.join(teacher_data.card_rows()) + '\n'
import apt_data   # 2026-12-17 空港イベントの選択カード(台本 apt_<都市>.py の CARDS)
_RAW += '\n'.join(apt_data.card_rows()) + '\n'
CARD = {}   # {'場面ID:番号': (種類, {選択肢キー: 英語ラベル})}
for _ln in _RAW.strip().splitlines():
    _p = [x.strip() for x in _ln.split('|')]
    _id, _kind = _p[0].split()
    CARD[_id] = (_kind, dict(x.split('=', 1) for x in _p[1:]))


def apply(D):
    """data.D の cards=1 の番すべてに、種類(ck)と各選択肢の英語ラベル(en)を足す。足りなければ例外(ビルドを止める)。"""
    import re
    seen = set()
    for x in D:
        for i, p in enumerate(x['pairs']):
            if not (isinstance(p, dict) and p.get('cards')): continue
            key = '%s:%d' % (x['id'], i)
            if key not in CARD: raise SystemExit('cardlabel_data.py に無いカードの番: ' + key)
            kind, lab = CARD[key]
            if kind not in KINDS: raise SystemExit('種類が未定義: %s %s' % (key, kind))
            ks = [o['k'] for o in p['opts']]
            if sorted(ks) != sorted(lab): raise SystemExit('英語ラベルの選択肢キーが合わない: %s %s≠%s' % (key, sorted(ks), sorted(lab)))
            for k, v in lab.items():
                if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9 ,'?!.+-]*", v) or len(v.split()) > 3:
                    raise SystemExit('英語ラベルは英字の1〜3語: %s %s=%r' % (key, k, v))
            p['ck'] = kind
            for o in p['opts']: o['en'] = lab[o['k']]
            seen.add(key)
    extra = set(CARD) - seen
    if extra: raise SystemExit('cardlabel_data.py にあるが台本に無い番: ' + ', '.join(sorted(extra)))
