# Hindi Learning Course: Specification and Source of Truth

This will be project which I can make static website on github pages to learn hindi. Build a Hindi learning tutorial that starts with the full Devanagari character set, moves through barakhadi, then simple words, then increasingly complex words, and finally beginner sentences. The website is the first delivery format, but the content model must remain linear and chapter-friendly so it can later become a Kindle book.


**Primary product goals**
1. Teach reading from simple to complex.
2. Keep every lesson reusable for both web and Kindle.
3. Maintain a growing word source file so future builds can include newly added words without rewriting page content by hand.


**Content sequence**
1. Full Hindi character lesson: all core vowels and consonants should be listed in the first lesson, not only a starter subset.
2. Barakhadi lesson: one single page is acceptable if it covers the full teaching set clearly.
3. Word lessons: many more words should be included, ordered from easy to difficult.
4. Sentence lessons: beginner sentences should include Hindi text, English pronunciation in Latin script, and English meaning.


**Transliteration and translation rules**
1. Sentences must include both English pronunciation and English translation.
2. Words should eventually include pronunciation too, even if sentence-level transliteration is the immediate minimum requirement.
3. Transliteration should be simple learner-friendly English, not academic transliteration.
4. English explanations should stay clear and direct for beginners.


**Pronunciation toggle behavior**
1. Word lessons and sentence lessons should include a toggle control for English pronunciation.
2. The toggle should let the learner show or hide pronunciation text without removing the Hindi script or English meaning.
3. The same interaction model should be used for both words and sentences so the site stays predictable.
4. The default state can be adjusted later, but the feature should be part of the core lesson experience.


**Word progression model**
1. Words will be stored with a complexity level from 1 to 10.
2. Level 1 should contain the simplest visually and phonetically readable words.
3. Higher levels should introduce longer words, denser matras, and conjuncts.
4. Example direction from current discussion: `गम` near 1, `राम` near 2, `प्रेम` near 9, `श्रद्धा` near 10.
5. Final level assignments can be revised over time as the content set grows.


**Exact level assignment rules**
1. Level 1: very short words with no conjuncts and no visually complex matras; ideal first-decode words.
2. Level 2: short words with one very common long vowel pattern such as ा.
3. Level 3: short everyday words with slightly less obvious sounds or one extra decoding step, but still no conjunct cluster.
4. Level 4: medium-short words with multiple syllables or mixed vowel patterns, still mostly clean letter-by-letter reading.
5. Level 5: longer common words or words introducing one clear conjunct such as `प्र`.
6. Level 6: common school or home vocabulary with extra length, multiple matras, or one moderately dense cluster.
7. Level 7: longer words that require steadier chunking, often with less familiar structure or repeated matra shifts.
8. Level 8: words with noticeable cluster density, reduced visual transparency, or more advanced reading rhythm.
9. Level 9: compact but difficult words, or longer words with multiple decoding challenges such as conjuncts plus matra variation.
10. Level 10: the most advanced learner words in this project, especially dense conjunct forms such as `श्र`, `ज्ञ`, `क्ष`, or words with multiple high-difficulty features together.


**How level decisions should be made**
1. Assign levels by reading difficulty, not by meaning difficulty.
2. Visual decoding difficulty matters more than word frequency.
3. Conjunct clusters raise level sharply.
4. Long but regular words can stay lower than short visually dense words.
5. Proper nouns are allowed if they are useful for early decoding practice.
6. Level values are editorial and should stay consistent across future additions.


**Content source of truth**
1. This file is the single editable source of truth for the specification and word bank.
2. New words should be added to the `WORD BANK` block below first.
3. Future lesson generation should pull from this file instead of hardcoding all word lists inside page templates.
4. Each word entry should include at least: complexity level, Devanagari word, pronunciation, English meaning, and optional notes.


**Build notes**
1. Run `python3 tools/build.py` from the repository root. It reads this file and writes the website into `docs/` (served by GitHub Pages) and a linear Kindle-ready manuscript into `book/`.
2. Duplicate words in the WORD BANK are allowed in this file. The build keeps the first entry for each Devanagari word and lists every duplicate and level conflict in `book/word-bank-report.md`, so levels are never changed silently.
3. Sentences live in the `SENTENCES` block at the end of this file. Each group becomes one sentence lesson, in the order the groups first appear.


**CHARACTER DATA**
The generator uses these blocks to build lessons 1 and 2. Keep one entry per line.


```text VOWELS
# devanagari | pronunciation
अ | a
आ | aa
इ | i
ई | ee
उ | u
ऊ | oo
ऋ | ri
ए | e
ऐ | ai
ओ | o
औ | au
अं | am / an
अः | ah
```


```text CONSONANTS
# group | devanagari | pronunciation
Velar | क | ka
Velar | ख | kha
Velar | ग | ga
Velar | घ | gha
Velar | ङ | nga
Palatal | च | cha
Palatal | छ | chha
Palatal | ज | ja
Palatal | झ | jha
Palatal | ञ | nya
Retroflex | ट | tta
Retroflex | ठ | ttha
Retroflex | ड | dda
Retroflex | ढ | ddha
Retroflex | ण | nna
Dental | त | ta
Dental | थ | tha
Dental | द | da
Dental | ध | dha
Dental | न | na
Labial | प | pa
Labial | फ | pha
Labial | ब | ba
Labial | भ | bha
Labial | म | ma
Semi-vowels and sibilants | य | ya
Semi-vowels and sibilants | र | ra
Semi-vowels and sibilants | ल | la
Semi-vowels and sibilants | व | va
Semi-vowels and sibilants | श | sha
Semi-vowels and sibilants | ष | ssha
Semi-vowels and sibilants | स | sa
Semi-vowels and sibilants | ह | ha
Additional Hindi forms | ड़ | rra
Additional Hindi forms | ढ़ | rrha
Additional Hindi forms | क्ष | ksha
Additional Hindi forms | त्र | tra
Additional Hindi forms | ज्ञ | gya / jnya
```


```text BARAKHADI
# consonant | pronunciation
क | ka
ख | kha
ग | ga
घ | gha
ङ | nga
च | cha
छ | chha
ज | ja
झ | jha
ञ | nya
ट | tta
ठ | ttha
ड | dda
ढ | ddha
ण | nna
त | ta
थ | tha
द | da
ध | dha
न | na
प | pa
फ | pha
ब | ba
भ | bha
म | ma
य | ya
र | ra
ल | la
व | va
श | sha
ष | ssha
स | sa
ह | ha
ड़ | rra
ढ़ | rrha
```


```text BARAKHADI VOWELS
# label | vowel sign
a |
aa | ा
i | ि
ee | ी
u | ु
oo | ू
e | े
ai | ै
o | ो
au | ौ
am | ं
ah | ः
```


**WORD BANK**
```text WORD BANK
# Hindi word bank
# Format:
# level | devanagari | pronunciation | english | notes
# Use levels from 1 to 10. Add new words anywhere; run tools/relevel.py to check levels.

# Level 1
1 | कम | kam | less | short and visually direct
1 | गम | gam | grief | short and visually direct
1 | जल | jal | water | very common simple structure
1 | वन | van | forest | simple no-matra word
1 | नम | nam | bow / salute | short and simple
1 | आम | aam | mango | long aa from initial vowel
1 | घर | ghar | house / home | introduces gh sound
1 | रथ | rath | chariot | final aspirated sound
1 | आप | aap | you / formal | formal pronoun with long vowel
1 | वह | vah | he / she / that | common demonstrative pronoun
1 | यह | yah | this | common demonstrative pronoun
1 | हम | ham | we | foundational pronoun
1 | कब | kab | when | short question word
1 | और | aur | and | common conjunction
1 | सब | sab | all | short quantifier
1 | आज | aaj | today | long aa vowel
1 | कल | kal | tomorrow / yesterday | meaning depends on context
1 | सच | sach | truth | final affricate sound
1 | डर | dar | fear | short retroflex consonant
1 | तब | tab | then / at that time | short connector
1 | जब | jab | when | short connector
1 | तक | tak | until / up to | common postposition
1 | पर | par | on / at | common postposition
1 | एक | ek | one | basic number
1 | छह | chhah | six | final aspirated sound
1 | आठ | aath | eight | retroflex aspirated sound
1 | दस | das | ten | basic number
1 | बस | bas | bus | short borrowed noun
1 | आग | aag | fire | long aa vowel
1 | मई | maee | May | vowel sequence

# Level 2
2 | राम | raam | Ram | long aa pattern
2 | नाम | naam | name | common long aa word
2 | दाल | daal | lentils | common home vocabulary
2 | नमक | namak | salt | simple three-part reading
2 | गगन | gagan | sky | repeated consonant pattern
2 | पवन | pavan | wind | short two-syllable word
2 | कमल | kamal | lotus | balanced beginner word
2 | मटर | matar | peas | common food word
2 | नगर | nagar | city | regular two-syllable word
2 | कला | kalaa | art | mixed short and long vowel pattern
2 | या | yaa | or | short conjunction
2 | अगर | agar | if | regular two-syllable connector
2 | था | thaa | was | aspirated past form
2 | आना | aanaa | to come | initial long vowel
2 | नया | nayaa | new | common adjective
2 | काम | kaam | work | long aa vowel
2 | समय | samay | time | regular two-syllable noun
2 | रात | raat | night | long aa vowel
2 | चाय | chaay | tea | diphthong vowel pattern
2 | शहर | shahar | city | regular two-syllable noun
2 | बात | baat | matter / talk | long aa vowel
2 | जगह | jagah | place | final aspirated sound
2 | हाथ | haath | hand | aspirated long vowel form
2 | आँख | aankh | eye | no conjunct; read letter by letter
2 | साल | saal | year | long aa vowel
2 | बाद | baad | after | long aa vowel
2 | ऊपर | oopar | above | long oo vowel
2 | पास | paas | near | long aa vowel
2 | गलत | galat | wrong | regular two-syllable word
2 | मदद | madad | help | repeated syllable pattern
2 | अंत | ant | end | no conjunct; read letter by letter
2 | साथ | saath | with | aspirated long vowel
2 | चार | chaar | four | long aa vowel
2 | सात | saat | seven | long aa vowel
2 | लाख | laakh | hundred thousand | aspirated long vowel
2 | आधा | aadhaa | half | aspirated long vowel
2 | साफ | saaf | clean / clear | long aa vowel
2 | खास | khaas | special | aspirated long vowel
2 | हवा | havaa | air / wind | common two-syllable noun
2 | याद | yaad | memory / remember | long aa vowel
2 | लाभ | laabh | benefit / profit | aspirated long vowel
2 | सफल | safal | successful | no conjunct; read letter by letter
2 | ऐसा | aisaa | such / like this | ai vowel pattern
2 | शाम | shaam | evening | long aa vowel
2 | रंग | rang | color | nasalized ending
2 | लाल | laal | red | long aa vowel
2 | हरा | haraa | green | long aa vowel
2 | भाई | bhaai | brother | aspirated vowel sequence
2 | बहन | bahan | sister | regular two-syllable noun
2 | तुम | tum | you | familiar pronoun
2 | वे | ve | they | short plural pronoun
2 | तो | to | then | short connector
2 | थे | the | were | aspirated plural past form
2 | कुछ | kuchh | some | final aspirated sound
2 | दिन | din | day | short common noun
2 | देश | desh | country | final sh sound
2 | सिर | sir | head | short common noun
2 | दिल | dil | heart | short common noun
2 | अभी | abhee | now | long ee vowel
2 | फिर | phir | again | aspirated consonant
2 | कभी | kabhee | ever / sometime | long ee vowel
2 | दूर | door | far | long oo vowel
2 | देर | der | late | long vowel pattern
2 | झूठ | jhooth | lie | aspirated long oo form
2 | सही | sahee | correct | long ee vowel
2 | दुख | dukh | sorrow | final aspirated consonant
2 | लिए | liye | for / taken | vowel sequence
2 | से | se | from / by | common postposition
2 | को | ko | to / on | common postposition
2 | दो | do | two | basic number
2 | तीन | teen | three | long ee vowel
2 | तेज | tez | fast / sharp | borrowed z sound
2 | फोन | fon | phone | borrowed aspirated sound
2 | खेल | khel | game / sport | aspirated consonant
2 | टीम | teem | team | borrowed long ee vowel
2 | फूल | phool | flower | aspirated long oo vowel
2 | नदी | nadee | river | long ee vowel
2 | धूप | dhoop | sunlight | aspirated long oo vowel
2 | ठीक | theek | okay / correct | aspirated long ee form
2 | कोई | koee | someone / any | vowel sequence
2 | उसे | use | to him / her | oblique pronoun
2 | तभी | tabhee | only then / then | long ee vowel
2 | जून | joon | June | long oo vowel
2 | पति | pati | husband | short two-syllable noun
2 | बुआ | buaa | paternal aunt | vowel sequence
2 | माला | maalaa | garland | repeating long aa sound
2 | बादल | baadal | cloud | common nature word with long vowel
2 | आकाश | aakaash | sky | visually longer but still common
2 | कौन | kaun | who | nasalized question word
2 | कहाँ | kahaan | where | nasalized question word
2 | हाँ | haan | yes | nasalized short response
2 | है | hai | is | foundational verb form
2 | करना | karnaa | to do | common infinitive
2 | जाना | jaanaa | to go | common infinitive
2 | खाना | khaanaa | to eat / food | aspirated initial sound
2 | रहना | rehnaa | to live / stay | aspirated middle sound
2 | चलना | chalnaa | to walk | common verb pattern
2 | उठना | uthnaa | to get up | retroflex aspirated sound
2 | बड़ा | badaa | big | retroflex consonant and long vowel
2 | सड़क | sadak | road | dotted retroflex consonant
2 | गाँव | gaanv | village | nasalized long vowel
2 | भाषा | bhaashaa | language | aspirated consonant and long vowels
2 | सवाल | savaal | question | common two-syllable noun
2 | जवाब | javaab | answer | long aa vowel
2 | पैर | pair | foot | ai vowel pattern
2 | यहाँ | yahaan | here | nasalized long vowel
2 | वहाँ | vahaan | there | nasalized long vowel
2 | अंदर | andar | inside | retroflex nasal sound
2 | बाहर | baahar | outside | aspirated consonant and long vowel
2 | पसंद | pasand | like / preference | no conjunct; read letter by letter
2 | कारण | kaaran | reason | long aa vowel and retroflex nasal
2 | रखना | rakhnaa | to keep | aspirated final consonant
2 | पाना | paanaa | to get / find | long aa vowel
2 | पाँच | paanch | five | nasalized long vowel
2 | नौ | nau | nine | au vowel pattern
2 | सौ | sau | hundred | au vowel pattern
2 | हजार | hazaar | thousand | long aa vowel
2 | पहला | pahlaa | first | ordinal adjective
2 | आसान | aasaan | easy | nasalized long vowel
2 | गंदा | gandaa | dirty | nasal consonant and long vowel
2 | ठंडा | thandaa | cold | retroflex aspirated sound
2 | समाज | samaaj | society | long aa vowel
2 | लगना | lagnaa | to seem / feel | common verb pattern
2 | सपना | sapnaa | dream | no conjunct; read letter by letter
2 | अवसर | avasar | opportunity | regular formal noun
2 | संभव | sambhav | possible | no conjunct; read letter by letter
2 | शायद | shaayad | perhaps | long vowel sequence
2 | लगभग | lagabhag | approximately | compound adverb
2 | अपना | apnaa | one's own | no conjunct; read letter by letter
2 | आपका | aapkaa | your / formal | possessive pronoun
2 | उसका | uskaa | his / her / its | possessive pronoun
2 | उनका | unkaa | their | possessive pronoun
2 | उतना | utnaa | that much | comparison word
2 | घंटा | ghantaa | hour | aspirated consonant and long vowel
2 | काला | kaalaa | black | long aa vowel
2 | मकान | makaan | house | long aa vowel
2 | वाहन | vaahan | vehicle | aspirated consonant and long vowel
2 | माता | maataa | mother | long aa vowel
2 | दादा | daadaa | paternal grandfather | repeated long vowel
2 | नाना | naanaa | maternal grandfather | repeated long vowel
2 | चाचा | chaachaa | paternal uncle | repeated aspirated sound
2 | मामा | maamaa | maternal uncle | repeated long vowel
2 | मानव | maanav | human | long aa vowel

# Level 3
3 | कोमल | komal | soft / Komal | longer vowel pattern
3 | नहीं | nahin | no / not | common negation
3 | होना | honaa | to be | common infinitive
3 | देना | denaa | to give | common infinitive
3 | लेना | lenaa | to take | common infinitive
3 | पीना | peenaa | to drink | initial long vowel
3 | बुरा | buraa | bad | regular adjective
3 | छोटा | chhotaa | small | aspirated initial sound
3 | बहुत | bahut | very | common intensifier
3 | आदमी | aadmee | man | long word with initial vowel
3 | पानी | paanee | water | long ee vowel
3 | जीवन | jeevan | life | long ee vowel and final syllable
3 | पहले | pahle | before / first | no conjunct; read letter by letter
3 | खोना | khonaa | to lose | aspirated initial sound
3 | जबकि | jabki | whereas / while | no conjunct; read letter by letter
3 | बिना | binaa | without | long aa vowel
3 | में | men | in | nasalized postposition
3 | पूरा | pooraa | complete / whole | long oo vowel
3 | कठिन | kathin | difficult | aspirated consonant
3 | धीमा | dheemaa | slow | aspirated consonant and long vowel
3 | टिकट | tiket | ticket | borrowed word
3 | ईमेल | eemel | email | borrowed word with long vowel
3 | नेता | netaa | leader | long vowels
3 | पेड़ | ped | tree | retroflex consonant
3 | जमीन | zameen | ground / land | borrowed z sound and long ee
3 | रोना | ronaa | to cry | long vowel
3 | सेवा | sevaa | service | long aa vowel
3 | कीमत | keemat | price | long ee vowel
3 | डेटा | detaa | data | borrowed word
3 | समूह | samooh | group | long oo vowel
3 | अतीत | ateet | past | long ee vowel
3 | विफल | vifal | unsuccessful | no conjunct; read letter by letter
3 | मेरा | meraa | my | common possessive
3 | हमें | hamen | to us | nasalized oblique pronoun
3 | उनको | unako | to them | longer oblique pronoun
3 | सुबह | subah | morning | final aspirated sound
3 | मिनट | minat | minute | borrowed word
3 | नीला | neelaa | blue | long ee and aa vowels
3 | पीला | peelaa | yellow | long ee and aa vowels
3 | सफेद | safed | white | long vowel pattern
3 | भूरा | bhooraa | brown | aspirated long oo vowel
3 | नियम | niyam | rule | consonant sequence
3 | साथी | saathee | companion / partner | aspirated long vowel
3 | पिता | pitaa | father | long aa vowel
3 | दादी | daadee | paternal grandmother | repeated syllable pattern
3 | नानी | naanee | maternal grandmother | repeated syllable pattern
3 | चाची | chaachee | paternal aunt | repeated syllable pattern
3 | मामी | maamee | maternal aunt | repeated syllable pattern
3 | फूफा | foofaa | paternal uncle by marriage | long oo vowel
3 | संसार | sansaar | world | nasal plus long vowel flow
3 | मैं | main | I | foundational pronoun
3 | हैं | hain | are | nasalized verb form
3 | होगी | hogee | will be | future verb form
3 | पैसा | paisaa | money | ai vowel pattern
3 | नीचे | neeche | below | long ee vowel
3 | खुशी | khushee | happiness | aspirated consonant and long ee
3 | मौका | maukaa | opportunity | au vowel pattern
3 | पढ़ना | padhnaa | to read | no conjunct; read letter by letter
3 | समझना | samajhnaa | to understand | aspirated consonant sequence
3 | बताना | bataanaa | to tell | common infinitive
3 | बनाना | banaanaa | to make | common infinitive
3 | बंद करना | band karnaa | to close | compound verb phrase
3 | बदलना | badalnaa | to change | common verb pattern
3 | जैसा | jaisaa | as / like | ai vowel and long aa
3 | फोटो | foto | photo | borrowed word
3 | सरकार | sarakaar | government | long aa vowel
3 | पहाड़ | pahaad | mountain | aspirated consonant and long vowel
3 | मौसम | mausam | weather | au vowel pattern
3 | आसमान | aasmaan | sky | no conjunct; read letter by letter
3 | जानना | jaannaa | to know | doubled nasal sound
3 | मानना | maannaa | to believe / accept | doubled nasal sound
3 | हँसना | hansnaa | to laugh | nasalized vowel
3 | हारना | haarnaa | to lose | long aa vowel
3 | सफलता | safaltaa | success | no conjunct; read letter by letter
3 | संगठन | sangathan | organization | aspirated consonant
3 | बैठक | baithak | meeting | ai vowel and aspirated consonant
3 | संबंध | sambandh | relationship | no conjunct; read letter by letter
3 | अचानक | achaanak | suddenly | repeated long vowel
3 | कभी-कभी | kabhee-kabhee | sometimes | repeated adverb
3 | किसी | kisee | someone / any | oblique pronoun
3 | मुझे | mujhe | to me | oblique pronoun
3 | किसे | kise | whom / to whom | oblique question word
3 | वैसा | vaisaa | like that | ai vowel pattern
3 | फिर भी | phir bhee | still / nevertheless | compound phrase
3 | नवंबर | navambar | November | no conjunct; read letter by letter
3 | कपड़ा | kapdaa | cloth / clothing | retroflex consonant
3 | नीति | neeti | policy / ethics | long ee vowel
3 | कौशल | kaushal | skill | au vowel pattern

# Level 4
4 | किताब | kitaab | book | common sentence word
4 | किसान | kisaan | farmer | regular but longer word
4 | मंदिर | mandir | temple | denser middle structure
4 | कैसे | kaise | how | diphthong vowel pattern
4 | देखना | dekhnaa | to see | no conjunct; read letter by letter
4 | बोलना | bolnaa | to speak | long verb form
4 | सुनना | sunnaa | to hear | doubled nasal sound
4 | थोड़ा | thodaa | little | aspirated consonant and long vowel
4 | महिला | mahilaa | woman | regular three-syllable noun
4 | दिमाग | dimaag | mind | longer common noun
4 | महीना | maheenaa | month | longer three-syllable noun
4 | हमेशा | hameshaa | always | longer adverb
4 | जरूरत | zaroorat | need | borrowed z sound and long vowel
4 | विचार | vichaar | thought / idea | long aa vowel and consonant sequence
4 | योजना | yojanaa | plan | palatal consonant and long aa
4 | अनुभव | anubhav | experience | aspirated final syllable
4 | सीखना | seekhnaa | to learn | no conjunct; read letter by letter
4 | लिखना | likhnaa | to write | aspirated final consonant
4 | पूछना | poochhnaa | to ask | no conjunct; read letter by letter
4 | खोलना | kholnaa | to open | aspirated initial sound
4 | बेचना | bechnaa | to sell | no conjunct; read letter by letter
4 | भेजना | bhejnaa | to send | aspirated initial sound
4 | मिलना | milnaa | to meet / receive | common verb pattern
4 | चुनना | chunnaa | to choose | doubled nasal sound
4 | इसलिए | isliye | therefore | longer connector
4 | वैसे | vaise | likewise / that way | ai vowel pattern
4 | करोड़ | karod | ten million | retroflex consonant
4 | दूसरा | doosraa | second / another | ordinal adjective
4 | तीसरा | teesraa | third | long ee vowel
4 | मजबूत | mazboot | strong | borrowed z sound and long vowel
4 | कमजोर | kamzor | weak | borrowed z sound
4 | सुंदर | sundar | beautiful | no conjunct; read letter by letter
4 | दुकान | dukaan | shop | long aa vowel
4 | गाड़ी | gaadee | vehicle / car | retroflex consonant and long vowel
4 | विमान | vimaan | airplane | long aa vowel
4 | संदेश | sandesh | message | nasal consonant and sh ending
4 | संगीत | sangeet | music | nasal consonant and long vowel
4 | कानून | kaanoon | law | long aa and oo vowels
4 | चुनाव | chunaav | election | au vowel pattern
4 | तकनीक | takneek | technology | no conjunct; read letter by letter
4 | बारिश | baarish | rain | long aa vowel and sh ending
4 | सोचना | sochnaa | to think | no conjunct; read letter by letter
4 | भूलना | bhoolnaa | to forget | aspirated long oo vowel
4 | जीतना | jeetnaa | to win | long ee vowel
4 | विकास | vikaas | development | long aa vowel
4 | तुरंत | turant | immediately | no conjunct; read letter by letter
4 | किसका | kiskaa | whose | possessive question word
4 | जितना | jitnaa | as much as | comparison word
4 | दोपहर | dopahar | afternoon | aspirated consonant
4 | सेकंड | sekand | second | borrowed word
4 | जनवरी | janavaree | January | borrowed month name
4 | फरवरी | faravaree | February | borrowed month name
4 | जुलाई | julaaee | July | au vowel pattern
4 | शांति | shaanti | peace | no conjunct; read letter by letter
4 | सहयोग | sahayog | cooperation | consonant sequence
4 | मेहनत | mehanat | hard work | aspirated consonant
4 | बाज़ार | baazaar | market | common real-life word
4 | लेकिन | lekin | but | common longer conjunction
4 | बैठना | baithnaa | to sit | ai vowel pattern
4 | समाधान | samaadhaan | solution | aspirated ending and long vowels
4 | उदाहरण | udaaharan | example | longer formal noun
4 | जरूरी | zarooree | necessary | borrowed z sound and long vowels
4 | ऑफिस | ofis | office | borrowed word
4 | पुलिस | pulis | police | borrowed word
4 | पकड़ना | pakadnaa | to catch | retroflex consonant
4 | कोशिश | koshish | attempt | borrowed consonant sequence
4 | असफलता | asafaltaa | failure | longer abstract noun
4 | संसाधन | sansaadhan | resource | no conjunct; read letter by letter
4 | विशेष | vishesh | special / particular | sh ending
4 | जोखिम | jokhim | risk | aspirated consonant
4 | लगातार | lagaataar | continuously | long vowel sequence
4 | संभवतः | sambhavatah | possibly | formal adverb ending
4 | परंपरा | paramparaa | tradition | repeated consonant pattern
4 | परिवार | parivaar | family | common home vocabulary with length
4 | पुराना | puraanaa | old | longer adjective
4 | सिखाना | sikhaanaa | to teach | aspirated middle sound
4 | खरीदना | khareednaa | to buy | longer verb with long vowel
4 | मोबाइल | mobaail | mobile phone | borrowed ai vowel
4 | इतिहास | itihaas | history | long aa vowel
4 | छोड़ना | chhodnaa | to leave | no conjunct; read letter by letter
4 | अधिकार | adhikaar | right / authority | aspirated sound and long vowel
4 | रोजगार | rozgaar | employment | borrowed z sound and long vowel
4 | नुकसान | nuksaan | loss / damage | no conjunct; read letter by letter
4 | परिणाम | parinaam | result | long aa vowel
4 | समुदाय | samudaay | community | au vowel and long aa
4 | सितंबर | sitambar | September | no conjunct; read letter by letter
4 | दिसंबर | disambar | December | no conjunct; read letter by letter
4 | सोमवार | somavaar | Monday | long vowel and compound form
4 | बुधवार | budhavaar | Wednesday | aspirated consonant
4 | शनिवार | shanivaar | Saturday | no conjunct; read letter by letter
4 | रविवार | ravivaar | Sunday | long vowel and compound form
4 | धीरे-धीरे | dheere-dheere | slowly | repeated adverb

# Level 5
5 | दुनिया | duniyaa | world | palatal nasal sequence
5 | शुरुआत | shuruaat | beginning | longer word with long vowels
5 | डिजिटल | dijital | digital | borrowed word
5 | कृपया | kripayaa | please | no conjunct; read letter by letter
5 | मंगलवार | mangalavaar | Tuesday | nasal consonant and long vowel
5 | गुलाबी | gulaabee | pink | long aa and ee vowels
5 | पड़ोसी | padoshee | neighbor | retroflex consonant and long ee
5 | जानकारी | jaanakaaree | information | longer abstract noun
5 | इंटरनेट | intarnet | internet | no conjunct; read letter by letter
5 | वीडियो | veediyo | video | borrowed word with long vowels
5 | ऑनलाइन | onlaain | online | borrowed word
5 | ऑफलाइन | oflaain | offline | borrowed word
5 | हालांकि | haalaanki | although | nasalized long vowel
5 | कामयाबी | kaamyaabee | success | no conjunct; read letter by letter
5 | खिलाड़ी | khilaadee | player | aspirated sound and long vowel
5 | चुनौती | chunautee | challenge | au vowel and long ee
5 | माफ़ कीजिए | maaf keejie | excuse me / forgive me | polite compound phrase
5 | गुरुवार | guruvaar | Thursday | compound form
5 | विशेष रूप से | vishesh roop se | especially | compound phrase
5 | स्तर | star | level | consonant cluster
5 | मध्य | madhya | middle | consonant cluster
5 | अन्य | anya | other | consonant cluster
5 | सत्य | satya | truth | consonant cluster
5 | क्या | kyaa | what | common question word
5 | अच्छा | achchhaa | good | doubled consonant pattern
5 | बच्चा | bachchaa | child | doubled consonant pattern
5 | प्यार | pyaar | love | consonant cluster and long aa
5 | सदस्य | sadasya | member | consonant cluster
5 | अवश्य | avashya | certainly | consonant cluster
5 | अक्सर | aksar | often | consonant cluster
5 | स्वयं | svayam | oneself | consonant cluster
5 | अगस्त | agast | August | consonant cluster
5 | उत्तर | uttar | north / answer | doubled consonant pattern
5 | उत्सव | utsav | festival | consonant cluster
5 | दोस्त | dost | friend | final consonant cluster
5 | स्कूल | skool | school | borrowed consonant cluster
5 | जल्दी | jaldee | quickly / early | consonant cluster
5 | फिल्म | film | film | final consonant cluster
5 | मूल्य | moolya | value | consonant cluster and long oo
5 | मुख्य | mukhya | main / chief | consonant cluster
5 | बल्कि | balki | rather / but rather | consonant cluster
5 | पत्नी | patnee | wife | consonant cluster and long ee
5 | अभ्यास | abhyaas | practice | conjunct in a common learner word
5 | रास्ता | raastaa | way | consonant cluster and long vowels
5 | सप्ताह | saptaah | week | consonant cluster
5 | समस्या | samasyaa | problem | consonant cluster and long vowel
5 | ज्यादा | zyaadaa | more / much | consonant cluster and long vowel
5 | संख्या | sankhyaa | number | conjunct and long vowel
5 | उत्पाद | utpaad | product | consonant cluster and long aa
5 | उपलब्ध | upalabdh | available | consonant cluster and aspirated ending
5 | स्वागत | svaagat | welcome | consonant cluster and long vowel
5 | सम्मान | sammaan | respect | doubled consonant and long vowel
5 | क्यों | kyon | why | nasalized question word
5 | गुस्सा | gussaa | anger | doubled consonant pattern
5 | स्टेशन | steshan | station | borrowed consonant cluster
5 | उम्मीद | ummeed | hope | doubled consonant and long ee
5 | भविष्य | bhavishya | future | consonant cluster
5 | नमस्ते | namaste | hello / goodbye | common greeting
5 | इन्हें | inhen | these / them | nasalized oblique pronoun
5 | उन्हें | unhen | those / them | nasalized oblique pronoun
5 | पश्चिम | pashchim | west | consonant cluster
5 | अध्यापक | adhyaapak | teacher | dense educational word
5 | अस्पताल | aspataal | hospital | consonant cluster and long vowel
5 | डॉक्टर | doktar | doctor | borrowed word
5 | व्यापार | vyaapaar | trade / business | consonant cluster and long vowels
5 | उत्पादन | utpaadan | production | consonant cluster and long vowels
5 | स्थिति | sthiti | situation / status | consonant cluster
5 | सामान्य | saamanya | general / ordinary | conjunct and long vowel
5 | धन्यवाद | dhanyavaad | thank you | consonant cluster and long vowel

# Level 6
6 | ईमानदारी | eemaandaaree | honesty | long abstract noun
6 | इंजीनियर | injeeniyar | engineer | longer borrowed word
6 | परियोजना | pariyojanaa | project | longer formal noun
6 | शुभकामनाएँ | shubhakaamanaen | best wishes | compound noun with nasal ending
6 | विश्वास | vishvaas | belief / trust | consonant cluster and long vowel
6 | स्थानीय | sthaaneey | local | consonant cluster and long ee
6 | अक्टूबर | aktoobar | October | consonant cluster
6 | उपलब्धि | upalabdhi | achievement | dense consonant cluster
6 | क्योंकि | kyonki | because | conjunct-like consonant sequence
6 | आवश्यकता | aavashyaktaa | need / requirement | long abstract noun
6 | निश्चित | nishchit | certain / fixed | dense consonant cluster
6 | बिल्कुल | bilkul | absolutely | doubled consonant pattern
6 | तुम्हें | tumhen | to you / familiar | nasalized oblique pronoun
6 | पृथ्वी | prithvee | earth | compact advanced reading form
6 | दृष्टि | drishti | vision | dense visual cluster
6 | इस्तेमाल | istemaal | use / usage | borrowed word with consonant cluster
6 | कंप्यूटर | kampyootar | computer | long borrowed word
6 | गुणवत्ता | gunavattaa | quality | doubled consonant and long vowel
6 | वास्तविक | vaastavik | real / actual | consonant cluster and long vowel
6 | वास्तव में | vaastav men | actually | compound adverbial phrase
6 | तुम्हारा | tumhaaraa | your / familiar | aspirated consonant and long vowel
6 | गर्म | garm | hot | consonant cluster
6 | धर्म | dharm | religion | consonant cluster
6 | दर्पण | darpan | mirror | introduces denser ending
6 | ग्रंथ | granth | book / tome | dense consonant stack
6 | छात्र | chhaatr | student | aspirated consonant cluster
6 | ऊर्जा | oorjaa | energy | long oo and consonant cluster
6 | मार्च | maarch | March | final consonant cluster
6 | शक्ति | shakti | power | compact dense cluster
6 | प्रेम | prem | love | short but conjunct-heavy
6 | प्रति | prati | per / toward | consonant cluster
6 | ट्रेन | tren | train | borrowed cluster
6 | पूर्व | poorv | east / former | long oo and cluster
6 | पुत्र | putra | son | consonant cluster
6 | प्रणाम | pranaam | greeting / salutation | introduces conjunct प्र
6 | प्रधान | pradhaan | chief / principal | conjunct plus long form
6 | प्रकार | prakaar | type / kind | consonant cluster and long vowel
6 | प्रभाव | prabhaav | effect / influence | consonant cluster and aspirated sound
6 | समर्थन | samarthan | support | aspirated consonants
6 | संपर्क | sampark | contact | consonant cluster
6 | ग्राहक | graahak | customer | consonant cluster and long vowel
6 | यात्रा | yaatraa | journey | consonant cluster and long vowels
6 | निर्णय | nirnay | decision | consonant cluster
6 | समुद्र | samudra | sea | consonant cluster
6 | उद्योग | udyog | industry | consonant cluster
6 | प्रगति | pragati | progress | consonant cluster
6 | केंद्र | kendra | center | consonant cluster
6 | सक्रिय | sakriya | active | consonant cluster
6 | वर्तमान | vartamaan | present / current | consonant cluster and long vowel
6 | अप्रैल | aprail | April | borrowed month name
6 | बुद्धि | buddhi | intellect / wisdom | doubled consonant
6 | पुत्री | putree | daughter | consonant cluster and long ee

# Level 7
7 | पुस्तकालय | pustakaalay | library | long academic word
7 | नेतृत्व | netritva | leadership | consonant cluster
7 | रिश्तेदार | rishtedaar | relative | consonant cluster and long vowel
7 | जिम्मेदारी | zimmedaaree | responsibility | long abstract noun
7 | मित्रता | mitrataa | friendship | cluster plus suffix
7 | प्रणाली | pranaalee | system | consonant cluster and long vowel
7 | प्रेरणा | prernaa | inspiration | consonant cluster and long vowel
7 | त्रिशूल | trishool | trident | advanced tr cluster
7 | पर्यावरण | paryaavaran | environment | multiple syllables and cluster
7 | रिपोर्ट | riport | report | borrowed word
7 | विद्यालय | vidyaalay | school | school vocabulary with cluster
7 | परिवर्तन | parivartan | change / transformation | consonant cluster
7 | शुक्रवार | shukravaar | Friday | consonant cluster and long vowel
7 | लोकप्रिय | lokapriya | popular | consonant cluster
7 | प्रतिदिन | pratidin | daily | consonant cluster

# Level 8
8 | लक्ष्य | lakshya | goal / target | dense consonant cluster
8 | प्रकृति | prakriti | nature | consonant cluster
8 | सार्वजनिक | saarvajanik | public | consonant cluster and long vowels
8 | संस्कृति | sanskriti | culture | more complex chunking
8 | उपयोगकर्ता | upayogakartaa | user | long compound noun
8 | स्वतंत्र | svatantra | independent | multi-step cluster reading
8 | प्रत्येक | pratyek | each / every | consonant cluster
8 | उद्देश्य | uddeshya | objective / purpose | doubled consonant and cluster

# Level 9
9 | ज्ञान | gyaan | knowledge | high-importance dense form
9 | राष्ट्र | raashtra | nation | dense consonant cluster
9 | चन्द्रमा | chandramaa | moon | conjunct plus multi-syllable flow
9 | शिक्षक | shikshak | teacher | cluster-based school word
9 | शिक्षा | shikshaa | education | consonant cluster
9 | दक्षिण | dakshin | south | consonant cluster
9 | व्यक्तिगत | vyaktigat | personal / individual | consonant cluster
9 | स्वतंत्रता | svatantrataa | freedom | multiple advanced clusters
9 | महत्वपूर्ण | mahatvapoorn | important | aspirated consonant and compound form
9 | प्रसिद्ध | prasiddh | famous | doubled consonant and aspirated ending
9 | कार्यक्रम | kaaryakram | program / event | compound consonant clusters

# Level 10
10 | विज्ञान | vigyaan | science | conjunct and nasalized vowel
10 | सुरक्षा | surakshaa | safety / security | consonant cluster and long vowel
10 | निष्क्रिय | nishkriya | inactive | dense consonant cluster
10 | सुरक्षित | surakshit | safe / secure | consonant cluster
10 | विशेषज्ञ | visheshagya | expert | dense consonant cluster
10 | स्वास्थ्य | svaasthya | health | dense consonant cluster
10 | अंतरराष्ट्रीय | antaraashtreey | international | long compound adjective
10 | श्रद्धा | shraddhaa | devotion / Shraddha | advanced conjunct cluster
10 | क्षेत्र | kshetra | area / field | dense consonant cluster
10 | क्षत्रिय | kshatriya | warrior class | advanced ksh cluster
10 | प्रक्रिया | prakriyaa | process | consonant cluster and long vowel
10 | प्रशिक्षण | prashikshan | training | multiple consonant clusters

```


**SENTENCES**
Beginner sentences, grouped into lessons. Each group becomes one sentence lesson, in order. Pronunciation uses the same simple learner spelling as the word bank.

```text SENTENCES
# group | devanagari | pronunciation | english

This and that | यह घर है। | yah ghar hai. | This is a house.
This and that | वह आम है। | vah aam hai. | That is a mango.
This and that | यह जल है। | yah jal hai. | This is water.
This and that | मैं राम हूँ। | main raam hoon. | I am Ram.
This and that | मेरा नाम राम है। | meraa naam raam hai. | My name is Ram.
This and that | यह मेरा घर है। | yah meraa ghar hai. | This is my house.
This and that | वह मेरा भाई है। | vah meraa bhaai hai. | He is my brother.
This and that | वह मेरी बहन है। | vah meree bahan hai. | She is my sister.

Describing things | पानी ठंडा है। | paanee thandaa hai. | The water is cold.
Describing things | घर बड़ा है। | ghar badaa hai. | The house is big.
Describing things | फूल लाल है। | phool laal hai. | The flower is red.
Describing things | आसमान नीला है। | aasmaan neelaa hai. | The sky is blue.
Describing things | किताब नई है। | kitaab naee hai. | The book is new.
Describing things | दुकान पास है। | dukaan paas hai. | The shop is near.
Describing things | चाय गर्म है। | chaay garm hai. | The tea is hot.
Describing things | हिंदी आसान है। | hindee aasaan hai. | Hindi is easy.

Daily actions | मैं पानी पीता हूँ। | main paanee peetaa hoon. | I drink water.
Daily actions | मैं खाना खाता हूँ। | main khaanaa khaataa hoon. | I eat food.
Daily actions | हम घर जाते हैं। | ham ghar jaate hain. | We go home.
Daily actions | वह किताब पढ़ती है। | vah kitaab padhtee hai. | She reads a book.
Daily actions | मैं हिंदी सीखता हूँ। | main hindee seekhtaa hoon. | I learn Hindi.
Daily actions | मुझे चाय पसंद है। | mujhe chaay pasand hai. | I like tea.
Daily actions | मुझे मदद चाहिए। | mujhe madad chaahiye. | I need help.
Daily actions | आज रविवार है। | aaj ravivaar hai. | Today is Sunday.

Questions and polite talk | नमस्ते, आप कैसे हैं? | namaste, aap kaise hain? | Hello, how are you?
Questions and polite talk | मैं ठीक हूँ, धन्यवाद। | main theek hoon, dhanyavaad. | I am fine, thank you.
Questions and polite talk | आपका नाम क्या है? | aapkaa naam kyaa hai? | What is your name?
Questions and polite talk | यह क्या है? | yah kyaa hai? | What is this?
Questions and polite talk | वह कौन है? | vah kaun hai? | Who is that?
Questions and polite talk | तुम कहाँ जाते हो? | tum kahaan jaate ho? | Where do you go?
Questions and polite talk | बस कब आएगी? | bas kab aaegee? | When will the bus come?
Questions and polite talk | कृपया धीरे बोलिए। | kripayaa dheere boliye. | Please speak slowly.
Questions and polite talk | माफ़ कीजिए, स्टेशन कहाँ है? | maaf keejie, steshan kahaan hai? | Excuse me, where is the station?

Longer sentences | मेरे पास दो किताबें हैं। | mere paas do kitaaben hain. | I have two books.
Longer sentences | मेरे परिवार में चार लोग हैं। | mere parivaar men chaar log hain. | There are four people in my family.
Longer sentences | कल बारिश होगी। | kal baarish hogee. | It will rain tomorrow.
Longer sentences | मैं सुबह जल्दी उठता हूँ। | main subah jaldee uthtaa hoon. | I get up early in the morning.
Longer sentences | हम शाम को बाहर खेलते हैं। | ham shaam ko baahar khelte hain. | We play outside in the evening.
Longer sentences | मेरी माँ शिक्षिका हैं। | meree maan shikshikaa hain. | My mother is a teacher.
Longer sentences | मुझे हिंदी पढ़ना अच्छा लगता है। | mujhe hindee padhnaa achchhaa lagtaa hai. | I like reading Hindi.
Longer sentences | अभ्यास से सफलता मिलती है। | abhyaas se safaltaa miltee hai. | Practice brings success.
```


**TRICKY SOUNDS**
Lesson 3 teaches the spellings that barakhadi alone does not explain: the silent final "a", र written on top or below, the ृ sign, half letters, special conjuncts, nasal marks, and dotted letters. Each topic has a short explanation in `TRICKY TOPICS` and examples in `TRICKY SOUNDS`. In the examples, `split` shows how the word is written piece by piece, and `pronunciation` shows how it is said.

```text TRICKY TOPICS
# topic | title | hindi label | explanation
schwa | The silent "a" | अ का लोप | Every consonant carries a short "a", but Hindi usually drops it at the end of a word, and often in the middle too. राम is "raam", not "raama". Words borrowed into English from Sanskrit keep the "a" (dharma, karma), but in everyday Hindi they are said "dharm" and "karm".
reph | र on top (reph) | रेफ | When र comes before another consonant with no vowel between, it is written as a small hook on top of the next letter. It is written last but said first: in धर्म you say ध, then r, then म, so "dharm".
rakar | र at the foot | र का पैर | When र comes after a consonant, it becomes a small slanted stroke at the bottom of that letter. प्र is "pr", क्र is "kr". With त it makes the special shape त्र "tr".
ri | The ृ sign, said "ri" | ऋ की मात्रा | ृ is the vowel ऋ written as a sign under a consonant. In Hindi it is said "ri": आकृति is "aakriti", जागृति is "jaagriti". Speakers of Gujarati and Marathi say it "ru" (aakruti, jaagruti), so you will hear both. It is a vowel sign, not a conjunct: कृ is क + ृ.
half | Half letters | आधे अक्षर | When two consonants meet with no vowel between, the first one usually loses its vertical stroke and becomes a half letter. Say it without its "a": in रास्ता the स् is just "s", so "raastaa".
special | Conjuncts with their own shape | विशेष संयुक्त अक्षर | A few conjuncts do not look like their parts, so learn them by sight. क्ष is "ksh", त्र is "tr", श्र is "shr", and ज्ञ is said "gy" in Hindi.
double | Doubled letters | दोहरे अक्षर | A half letter followed by the same sound means you hold that sound a little longer. अच्छा is "ach-chhaa", सम्मान is "sam-maan".
anusvara | The dot on top ं | अनुस्वार | The dot adds a nasal sound that matches the next letter: "n" before most letters, "m" before प फ ब भ म, and "ng" before क ख ग घ. At the end of a word it makes the vowel nasal.
chandrabindu | The moon and dot ँ | चंद्रबिंदु | The moon with a dot makes the vowel sound through the nose, without a full "n". In this course it is shown as "n" in the pronunciation: हाँ is "haan", said with a nasal "aa".
nukta | Letters with a dot below | नुक़्ता | A dot under a letter changes its sound. ड़ and ढ़ are a quick flap of the tongue, close to "r". ज़ is "z" and फ़ is "f", used mostly in words from Persian, Arabic, and English.
visarga | The two dots ः | विसर्ग | The two dots after a letter add a soft breath, like a short "h". It appears mostly in formal words.
o-sign | The ॉ sign for English "o" | ऑ की मात्रा | The sign ॉ (and the letter ऑ) writes the open "o" sound of English words like doctor and office.
i-first | ि is written first | छोटी इ की मात्रा | The short i sign is written before the consonant, but you say it after. In कि the line comes first on paper, yet you say "k" then "i". With a conjunct, the sign sits before the whole group: in मित्र it belongs to म.
```

```text TRICKY SOUNDS
# topic | hindi | split | pronunciation | english
schwa | राम | रा + म | raam | Ram
schwa | कमल | क + म + ल | kamal | lotus
schwa | घर | घ + र | ghar | house
schwa | सपना | स + प + ना | sapnaa | dream
schwa | समझना | स + म + झ + ना | samajhnaa | to understand
schwa | बदलना | ब + द + ल + ना | badalnaa | to change
reph | धर्म | ध + र्म | dharm | religion / duty
reph | कर्म | क + र्म | karm | action / deed
reph | गर्म | ग + र्म | garm | hot
reph | दर्पण | द + र्प + ण | darpan | mirror
reph | सूर्य | सू + र्य | soorya | sun
reph | ऊर्जा | ऊ + र्जा | oorjaa | energy
rakar | प्रेम | प्रे + म | prem | love
rakar | क्रम | क्र + म | kram | order / sequence
rakar | ग्रह | ग्र + ह | grah | planet
rakar | ट्रेन | ट्रे + न | tren | train
rakar | मित्र | मि + त्र | mitr | friend
rakar | चंद्र | चं + द्र | chandr | moon
ri | आकृति | आ + कृ + ति | aakriti | shape / form
ri | जागृति | जा + गृ + ति | jaagriti | awakening / awareness
ri | कृपया | कृ + प + या | kripayaa | please
ri | अमृत | अ + मृ + त | amrit | nectar
ri | पृथ्वी | पृ + थ्वी | prithvee | earth
ri | ऋषि | ऋ + षि | rishi | sage
half | रास्ता | रा + स्ता | raastaa | way
half | धन्यवाद | ध + न्य + वा + द | dhanyavaad | thank you
half | क्या | क्या | kyaa | what
half | प्यार | प्या + र | pyaar | love
half | स्कूल | स्कू + ल | skool | school
half | जल्दी | ज + ल्दी | jaldee | quickly
special | क्षमा | क्ष + मा | kshamaa | forgiveness
special | शिक्षा | शि + क्षा | shikshaa | education
special | त्रिशूल | त्रि + शू + ल | trishool | trident
special | ज्ञान | ज्ञा + न | gyaan | knowledge
special | श्रम | श्र + म | shram | labour
special | श्रद्धा | श्र + द्धा | shraddhaa | devotion
double | अच्छा | अ + च्छा | achchhaa | good
double | बच्चा | ब + च्चा | bachchaa | child
double | गुस्सा | गु + स्सा | gussaa | anger
double | सम्मान | स + म्मा + न | sammaan | respect
anusvara | अंदर | अं + द + र | andar | inside
anusvara | ठंडा | ठं + डा | thandaa | cold
anusvara | संबंध | सं + बं + ध | sambandh | relationship
anusvara | रंग | रं + ग | rang | colour
anusvara | हिंदी | हिं + दी | hindee | Hindi
anusvara | नहीं | न + हीं | nahin | no / not
chandrabindu | हाँ | हाँ | haan | yes
chandrabindu | माँ | माँ | maan | mother
chandrabindu | गाँव | गाँ + व | gaanv | village
chandrabindu | आँख | आँ + ख | aankh | eye
chandrabindu | हँसना | हँ + स + ना | hansnaa | to laugh
nukta | पेड़ | पे + ड़ | ped | tree
nukta | बड़ा | ब + ड़ा | badaa | big
nukta | पढ़ना | प + ढ़ + ना | padhnaa | to read
nukta | ज़मीन | ज़ + मी + न | zameen | ground
nukta | फ़िल्म | फ़ि + ल्म | film | film
visarga | दुःख | दुः + ख | duhkh | sorrow
visarga | अतः | अ + तः | atah | therefore
visarga | संभवतः | सं + भ + व + तः | sambhavatah | possibly
o-sign | डॉक्टर | डॉ + क्ट + र | doktar | doctor
o-sign | ऑफिस | ऑ + फि + स | ofis | office
o-sign | कॉलेज | कॉ + ले + ज | kolej | college
i-first | किताब | कि + ता + ब | kitaab | book
i-first | दिन | दि + न | din | day
i-first | लिखना | लि + ख + ना | likhnaa | to write
i-first | मित्र | मि + त्र | mitr | friend
```
