club_description = \
    ("(не)Ленкин клуб @lenka_ne_club — это клуб для тех, кто хочет становиться лучше как системный "
     "(инфраструктурный) программист (в противовес продуктовой разработке). \n\n"
     "Обсуждаем распределенные системы, базы данных, data streaming и все, что рядом находится. Фокус — прикладные "
     "знания, которые помогут в работе.")

how_to_present_description = \
    ("Ура спасибо! Клуб живет за счет волонтеров, которые делают презентации, так что нам это очень кстати!\n\n"
     "Принцип заключается в том, что на обсуждение на звонках приходят только те люди, кто уже сам прочитал главу, "
     "так что твоя презентация не должна покрывать и пересказывать всю главу. Ты можешь сосредоточиться только на "
     "том, что особенно тебя заинтересовало!\n\n"
     "➡️ Что если я прочитала главу, но не поняла ее полностью? Отлично, для того мы и ходим на звонки, чтобы "
     "обсудить, кто что понял, а кто что не понял. Абсолютно нормально, если в какой-то части презентации ты скажешь "
     "'автор пишет вот это, я поняла это вот так, но не уверена, что это правильно. Как вы поняли это?'\n\n"
     "Ценность звонков — именно в обсуждении и обмене опытом.\n\n"
     "Когде решишься, просто найди свободный слот в расписании и запишись в "
     "<a href='https://docs.google.com/spreadsheets/d/1qsuaSn0ZkBmldY8hVnKWe41sSgaPG8ekd83csSUh5Qk/edit?gid=0#gid=0'>таблицу</a>. "
     "После звонка пожалуйста оставь ссылку на свои слайды, чтобы другие могли при желании к ним вернуться. "
     "Никого спрашивать и ничего согласовывать не надо.")

mock_leetcode_reminder = ("Фокус этой недели — {}."
                          "\n\nЗапишись сегодня, чтобы на выходных пройти leetcode мок-собеседование! "
                          "Завтра уже будут объявлены пары")

mock_leetcode_topic_announcement = \
    ("Фокус этой недели — {}."
     "\n\nВыбери две задачи (основную и запасную), желательно уровня medium, и запишись в боте @neLenkin_bot командой"
     " /leetcode_register, сами встречи будут на +- выходных."
     "\n\nЕсли хочешь вспомнить формат мока, вот  <a href='https://youtu.be/XKu_SEDAykw?si=PGww6YoPzksz-_h6'>видео с демо</a> "
     "собеса из Google.")

error_description = \
    "Упс, случилась ошибка в боте. Попробуй заново с команды /start. Я уже оповестил о случившемся Ленку"

leetcode_course_id: int = 7
sre_course_id: int = 8
ddia_4_course_id: int = 10
grind_course_id: int = 11
codecrafters_course_id: int = 12
aoc_course_id: int = 13
dmls_course_id: int = 14
codecrafters_kafka_course_id: int = 15
ddia_5_course_id: int = 16
leetcode_grind_3_course_id: int = 17
the_swe_guide_course_id: int = 18
fly_io_gossip_course_id: int = 19
building_llm_from_scratch: int = 20
ddia_6_course_id: int = 21
build_llm_from_scratch_2: int = 22
leetcode_grind_4_course_id: int = 23
random_coffee_course_id: int = 24

id_to_description = {
    grind_course_id: "Мы собираемся вместе чтобы прорешать Blind-75 — список из 75 задач на самые популярные темы на "
                     "собеседованиях. Каждую неделю участвующие прорешивают задачи на определенную тему до звонка в "
                     "своем темпе, на звонке докладчик показывает свои решения и отвечает на вопросы.\n\nПервый "
                     "созвон — в среду, 3 сентября 2025",
    dmls_course_id: "Мы читаем <a href='https://www.oreilly.com/library/view/designing-machine-learning/9781098107956"
                    "/'>Designing ML Systems</a> от Chip Huyen. Звонки проходят каждый вторник в 19:00 по Берлину. "
                    "Первый звонок — 27 января 2026 года.\n\nТаблица с расписанием и докладчиками <a "
                    "href='https://docs.google.com/spreadsheets/d/12ZfAfGceVuPZZoWbmHaSPcwe1mLTl9Jg9YONP7JkmsQ/edit"
                    "?gid=0'>вот</a>.",
    ddia_4_course_id: "14 августа 2025 мы начнем читать Designing Data-Intensive Applications с начала! Подпишись на "
                      "обновления потока 👇 и ты будешь получать новости по потоку и ссылку на звонок. Звонки "
                      "проходят по четвергам в 18:00 по Берлину, неважно, летнее или зимнее время в Берлине.",
    sre_course_id: "SRE Book — книга про принципы и практики работы Site Reliability Engineer команды в Google. Книга "
                   "является сборником эссе от разных авторов, поэтому присоединиться к нам можно в любой момент. "
                   "Ссылка на книгу <a href='https://sre.google/sre-book/table-of-contents/'>вот</a>.\n\nБольше "
                   "подробностей — <a href='t.me/lenka_ne_club/7272'>в группе</a>. Звонки проходят каждый вторник в "
                   "18:00 по Белграду. Следить за расписанием можно <a "
                   "href='https://docs.google.com/spreadsheets/d/1J15WCQyITeDZR64G9Ymf-pT_zSJm3m9Kvorp48ecy10/edit"
                   "?gid=0#gid=0'>в этой таблице</a>.",
    codecrafters_course_id: "Мы много читали — настало время самим что-то написать!\n\nБудем писать свой Redis с нуля "
                            "по <a href='https://app.codecrafters.io/courses/redis/overview'>инструкции из "
                            "CodeCrafters</a>. Redis — это быстрая in-memory база данных, которую используют почти в "
                            "каждом большом проекте. Написать свою реализацию Redis — отличный способ понять, "
                            "как устроено сетевое взаимодействие, парсинг протоколов и хранение данных.\n\nБольше "
                            "подробностей — <a href='t.me/lenka_ne_club/11504'>в группе</a>. Звонки проходят каждый "
                            "вторник в 18:00 по Берлину.",
    codecrafters_kafka_course_id: "Мы пишем свою Kafka с нуля по <a "
                                  "href='https://app.codecrafters.io/courses/kafka/overview'>инструкции из "
                                  "CodeCrafters</a>. Kafka — это распределенная очередь сообщений. Написать свою "
                                  "реализацию Kafka — отличный способ понять, как устроено сетевое взаимодействие, "
                                  "парсинг протоколов и хранение данных.\n\nРасписание тем и докладчики — <a "
                                  "href='https://docs.google.com/spreadsheets/d"
                                  "/11N3WttQfo1FwPj815aedUTP8bgu2Ka1HTkdxopZ0MnA/edit?usp=sharing'>в таблице</a>. "
                                  "Звонки проходят каждую среду в 18:00 по Берлину, первый звонок — 18 февраля 2026.",
    leetcode_course_id: "Прорешивать Leetcode — это хорошо, но на реальном собеседовании важно уметь рассказать ход "
                        "решения, иногда на английском! В клубе мы практикуемся проходить собеседования в формате, "
                        "приближенном к реальности.\n\nДва человека из пары созваниваются в удобное для них время ("
                        "рассчитывай на полтора часа) и проводят мок-собеседование. Сначала первый партнер выступает "
                        "в качестве интервьюера, а второй в качестве кандидата решает задачу. Потом партнеры меняются "
                        "местами. Больше подробностей — <a href='https://t.me/lenka_ne_club/6833/6834'>в закрепленном "
                        "сообщении</a>!",
    ddia_5_course_id: "Мы читаем <a href='https://www.oreilly.com/library/view/designing-data-intensive-applications"
                      "/9781098119058/'>Designing Data-Intensive Applications, второе издание</a>. Звонки проходят "
                      "каждый четверг в 18:00 по Берлину. Первый звонок — 5 марта 2026 года."
                      "\n\nТаблица с расписанием и докладчиками <a "
                      "href='https://docs.google.com/spreadsheets/d/1Q1brVbkrS-PDNRrmigOVN_AF8yGGHslLsBzVumkv9-0/edit"
                      "?gid=0#gid=0'>вот</a>.",
    leetcode_grind_3_course_id: "Мы собираемся вместе чтобы прорешать <a "
                                "href='https://neetcode.io/practice/practice/blind75'>Blind-75</a>  — список из 75 "
                                "задач на самые популярные темы на собеседованиях. Каждую неделю участники "
                                "прорешивают задачи на определенную тему до звонка в своем темпе, на звонке докладчик "
                                "показывает свои решения и отвечает на вопросы.\n\nЗвонки проходят по понедельникам в "
                                "18:00 по Берлину. Первый созвон — 16 марта 2026.\n\nТаблица с расписанием и "
                                "докладчиками <a "
                                "href='https://docs.google.com/spreadsheets/d/1ddCs4c4km3qFeyzyvzuQn6a9lC_V5M2ocyT8w9ShBwg/edit?usp=sharing'>вот</a>.",
    the_swe_guide_course_id: "Мы читаем <a href='https://www.engguidebook.com/'>The Software Engineer's Guidebook</a>. "
                             "Это книга, после которой мы не будем барахтаться как котята в огромном непонятном "
                             "корпоративном мире, а поймем, какие есть компании (и их tiers), что ожидают от "
                             "программиста на каждом этапе карьеры, как получить promotion и не выгореть.\n\n"
                             "Звонки проходят по вторникам в 19:00 по Берлину. Первый звонок — 12 мая 2026 года."
                             "\n\nТаблица с расписанием и докладчиками"
                             " <a href='https://docs.google.com/spreadsheets/d/1yDqwxZrRYHwL_zp9l64khnQY2Y4IBgl9Pk85b51G0pg/edit?gid=0#gid=0'>"
                             "вот</a>.",
    fly_io_gossip_course_id: "Мы вместе пишем распределенную систему по серии челленджей на https://fly.io/dist-sys/."
                             "\n\nВ челленджах можно написать свою реализацию Unique ID Generation, Grow-Only Counter и "
                             "Totally-Available Transactions."
                             "\n\nРасписание тем и докладчики — "
                             "<a href='https://docs.google.com/spreadsheets/d/1XJoK3KGMpUklEdDbH4vu3Mug5yTr3xVMrGX9Pd4p2BQ/edit?gid=0#gid=0'>в таблице</a>."
                             "\n\nЗвонки проходят каждую среду в 19:00 по Берлину, первый звонок — 27 мая 2026.",
    building_llm_from_scratch: "Мы будем писать свою LLM c нуля! Идем по материалам из https://sebastianraschka.com/llms-from-scratch/."
                               "\n\nЗвонки проходят по пятницам в 18:00 по Берлину. Первый созвон — 26 июня 2026."
                               "\n\nТаблица с расписанием и "
                                "докладчиками <a href='https://docs.google.com/spreadsheets/d/1gRVc6WTcDxq-FLSwSfclxTC1CV6Ieitz72zDHZ4WebQ/edit?usp=sharing'>вот</a>.",
    ddia_6_course_id: "Мы читаем <a href='https://www.oreilly.com/library/view/designing-data-intensive-applications"
                      "/9781098119058/'>Designing Data-Intensive Applications, второе издание</a>. Звонки проходят "
                      "каждый четверг в 18:00 по Берлину. Первый звонок — 27 августа 2026 года."
                      "\n\nТаблица с расписанием и докладчиками "
                      "<a href='https://docs.google.com/spreadsheets/d/1Qj7BoFW_kdtVlxH26C1GTu1Lswgfa2wDE28hOXy_aCo/edit?usp=sharing'>"
                      "вот</a>.",
    build_llm_from_scratch_2: "Мы будем писать свою LLM c нуля! Идем по материалам из https://sebastianraschka.com/llms-from-scratch/."
                               "\n\nЗвонки проходят по средам в 18:00 по Берлину. Первый созвон — 2 сентября 2026."
                               "\n\nТаблица с расписанием и "
                               "докладчиками <a href='https://docs.google.com/spreadsheets/d/1k0uj0MWUcSZanPlEQ7P6on_YmxLrNq4CS69mozRzGSo/edit?usp=sharing'>вот</a>.",
    leetcode_grind_4_course_id: "Мы прорешиваем <a href='https://neetcode.io/practice/practice/blind75'>Blind-75</a> "
                                "— список из 75 задач на самые популярные темы на собеседованиях. Каждую неделю участники "
                                "прорешивают задачи на определенную тему до звонка в своем темпе, на звонке докладчик "
                                "показывает свои решения и отвечает на вопросы."
                                "\n\nЗвонки проходят по вторникам в 19:00 по Берлину. Первый созвон — 8 сентября 2026."
                                "\n\nТаблица с расписанием и докладчиками <a "
                                "href='https://docs.google.com/spreadsheets/d/1iLCt6j89aLiekSE5aP2CGe11lSwBrZ6XRFTiSHASq2E/edit?usp=sharing'>вот</a>.",
}

cta_string = "Нажми кнопку \"Хочу участвовать\" чтобы получать уведомления о потоке"
enroll_description = "Бот будет присылать тебе с ссылку на Zoom звонок за пять минут до звонка!"
unenroll_description = "Бот больше не будет присылать тебе новости о потоке"

mocks_enroll_description = "Бот будет присылать тебе тему неделю по понедельникам."
mocks_unenroll_description = "Бот больше не будет присылать тебе тему неделю для Leetcode моков."

before_call_reminder = "Обсуждаем {} через 5 минут!"

leetcode_register_ask_timeslots = ("В какое время можешь созвониться? Чем больше слотов отметишь, тем больше "
                                   "вероятность, что я смогу найти тебе парнера! Время указано по Москве. "
                                   "\n\nВыбери хотя бы один слот.")

leetcode_register_timeslots = ['Пятница 19:00', 'Суббота 12:00', 'Суббота 15:00', 'Суббота 19:00', 'Воскресенье 12:00',
                               'Воскресенье 15:00', 'Воскресенье 19:00', 'Понедельник 12:00',
                               'Понедельник 15:00', 'Понедельник 19:00']

leetcode_language_options = ['Русский', 'Английский']
