# humanizer-ru-academique

Agent skill для русского академического текста. Убирает признаки машинной генерации, сохраняя числа, даты, номера статей, цитаты в «...», сноски и смысл.

Fusion des règles de [blader/humanizer](https://github.com/blader/humanizer), [smixs/humanizer-ru](https://github.com/smixs/humanizer-ru), [Vladimir-Human/humanizer-ru](https://github.com/Vladimir-Human/humanizer-ru) и [ilyautov/humanizer-ru](https://github.com/ilyautov/humanizer-ru), adaptée aux ВКР: инварианты факта, токены сносок, контроль объёма.

## Установка

    npx skills add issatenor2023-ui/humanizer-ru-academique

Или вручную:

    git clone https://github.com/issatenor2023-ui/humanizer-ru-academique.git ~/.claude/skills/humanizer-ru-academique

## Что внутри

| Файл | Назначение |
|---|---|
| SKILL.md | сам навык: инварианты, 24 признака, порядок работы, целевые замеры |
| README_FR.md | mode d'emploi en français |
| check_style.py | контроль: длина фраз, доля 25+ и 6− слов, формулы, сноски, пропавшие числа и цитаты |

## Контроль

    python3 check_style.py глава.docx
    python3 check_style.py до.docx после.docx

## Границы

Навык не обещает процент. Детекторы вероятностные; на сплошной прозе счётчик остаётся высоким при любом качестве фраз. Гомоглифы и невидимые символы не используются: в «Антиплагиате» это метка «Подозрительный документ».

Лицензия MIT.
