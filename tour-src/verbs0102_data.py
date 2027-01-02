# -*- coding: utf-8 -*-
"""動詞のコンパス(キング 2027-01-02)の、動詞の表。光らせる決まりは verbcompass0102.js の先頭。
   IRR  形が不規則な動詞   : 基本の形 = ほかの形
   REG  規則どおりの動詞   : 基本の形だけ書けば、-s -ed -ing は自分で作る
   AMB  名詞や形容詞にもなる語: 動詞の位置(主語・to・助動詞のあと、文の頭など)にある時だけ動詞とみる
   NOUNING -ing で終わるが動詞ではない語
   FIX  決まりでは正しく見つけられない文: 文 = 光らせる語(「語#2」は2つ目のその語)。1つずつ読んで決めたもの"""
IRR = '''be=been being|become=becomes became becoming|begin=begins began begun beginning|break=breaks broke breaking|bring=brings brought bringing|build=builds built building|buy=buys bought buying
catch=catches caught catching|choose=chooses chose chosen choosing|come=comes came coming|cost=costs costing|cut=cuts cutting|do=does did done doing|draw=draws drew drawn|drink=drinks drank drunk drinking|drive=drives drove driven driving
eat=eats ate eaten eating|fall=falls fell fallen falling|feel=feels felt feeling|find=finds found finding|fly=flies flew flown flying|forget=forgets forgot forgotten|get=gets got gotten getting|give=gives gave given giving|go=goes went gone going
grow=grows grew grown growing|hang=hangs hung hanging|have=has had having|hear=hears heard hearing|hold=holds held holding|keep=keeps kept keeping|know=knows knew known knowing|leave=leaves left leaving|lend=lends lent lending|let=lets letting
lie=lies lay lying|light=lights lit lighting|lose=loses lost losing|make=makes made making|mean=means meant meaning|meet=meets met meeting|pay=pays paid paying|put=puts putting|read=reads reading|ride=rides rode ridden riding|ring=rings rang rung ringing
run=runs ran running|say=says said saying|see=sees saw seen seeing|sell=sells sold selling|send=sends sent sending|set=sets setting|shine=shines shone shining|show=shows showed shown showing|sing=sings sang sung singing|sit=sits sat sitting|sleep=sleeps slept sleeping
smell=smells smelled smelling|speak=speaks spoke spoken speaking|spend=spends spent spending|stand=stands stood standing|swim=swims swam swum swimming|take=takes took taken taking|teach=teaches taught teaching|tell=tells told telling|think=thinks thought thinking
throw=throws threw thrown throwing|understand=understands understood|wake=wakes woke waking|wear=wears wore worn wearing|win=wins won winning|write=writes wrote written writing'''
REG = '''add agree allow answer arrive ask believe board book borrow breathe call care carry change charge check clean clear climb close collect come count cover cross cry dance decide declare dream dress dry end enjoy enter exchange explain explore face fill finish fish fit follow guess hand happen hate head help hike
hope hurry imagine interest introduce invite join joke jump kick kiss laugh learn lift like listen live lock look love mark match mind miss mix move need notice offer open order pack park pass pick plan play point pose practice prefer press print promise pull push reach receive recommend refill register relax remember remind
rent repeat reserve rest return rush save scare scoop seal search seem separate serve share shave shop shout sign skip slice slip smile snorkel spot reckon thank message cook restart land fancy sound splash start stay step stop stretch surf surprise switch talk tap taste tip touch travel trust try turn use visit wait walk want warm wash waste watch water wave whisper wish wonder work worry wrap yell'''
AMB = '''cook spot message fancy land answer book board break call care catch change charge check clean clear climb close cost count cover cross cry cut dance draw dream dress drink drive dry end exchange face fall fill finish fish fit fly guess hand hang head help hike hold hope hurry interest joke jump kick kiss lead leave left let lie lift light like live lock look lost love
mark match mean meet mind miss mix move notice offer open order pack park pass pay pick plan play point pose practice present press print promise pull push rain reach read rent repeat rest return ride ring run rush save scoop seal search separate serve set shake shape share shave shine shop shout show sign skip sleep slice slip smell smile snow sound spend splash
stand start stay step stop stretch surf surprise swim switch talk tap taste time tip touch travel trust turn visit wait walk warm wash watch water wave wear whisper win wish wonder work wrap building buildings dining drinks found sat saw lights leaves plans plants rides shops shows signs smiles stalls stars steps stops tips turns waves works passes flies
boarding booking parking seating shopping viewing opening closing surfing swimming hiking walking cooking cleaning lighting setting meaning feeling greeting beginning ending landing sailing bring made closed finished grilled boiled mixed packed printed scared sealed surprised tired worried crowded fixed separated shaved dried burned excited interested prepared used supposed married broken'''
NOUNING = '''morning evening something anything nothing everything thing things king ring string spring ceiling wedding during clothing pudding topping toppings sparkling freezing amazing interesting exciting boring relaxing surprising refreshing willing outing railing sibling darling sterling beijing'''
FIX = {
    'Or lost this time?': '',
    'A butterfly sat on your bag last time, right?': 'sat',
    'Anything made of glass?': 'made', 'Anything made of wood?': 'made', 'Something made of cork, or something ceramic?': 'made',
    'Nothing left behind?': 'left', 'Notice anything different today?': 'Notice', 'So, what surprised you most here?': 'surprised',
    'Just look, okay?': 'look', 'Or just look?': 'look', 'From here, the lights look like stars, don\'t they?': 'look don\'t',
    'Humans walk on tiptoe at night, right?': 'walk', 'King, what if the tiles break on the plane?': 'break', 'Your train leaves later, yes?': 'leaves',
    'Stay, or walk across?': 'Stay walk', 'Sleep, or watch the road?': 'Sleep watch', 'Walk, or take the shuttle?': 'Walk take', 'Walk, or shall I show you the way?': 'Walk shall show',
    'You walking across the bridge?': 'walking', 'Go close, or stay back?': 'Go stay', 'Still hoping to see it open?': 'hoping see',
    'Rome always calls you back, doesn\'t it?': 'calls doesn\'t', 'Someone climbs up there and winds it?': 'climbs winds', 'Did you hear Big Ben ring?': 'Did hear ring',
    'Got a hat and water?': 'Got', 'Got your hat and water again?': 'Got',
    'You fill in the details online before you fly, okay?': 'fill fly',
}


def js():
    import re
    irr = {}
    for p in re.split(r'[|\n]', IRR.strip()):
        b, f = p.split('='); irr[b] = f.split()
    return dict(irr=irr, reg=sorted(set(REG.split())), amb=sorted(set(AMB.split())), noun=sorted(set(NOUNING.split())), fix=FIX)
