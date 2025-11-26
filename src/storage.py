from typing import Dict

from src.models import Term

data: Dict[str, Term] = {
    "fps": Term(
        title="fps",
        definition="Количество сменяемых на интерфейсе кадров за секунду.",
        source_link="https://developer.mozilla.org/ru/docs/Glossary/FPS",
    ),
    "gpu": Term(
        title="gpu",
        definition="Графический процессор.",
        source_link="https://developer.mozilla.org/en-US/docs/Glossary/GPU",
    ),
    "fcp": Term(
        title="fcp",
        definition="Время до появления первого контента на странице.",
        source_link="https://developer.mozilla.org/ru/docs/Glossary/First_contentful_paint",
    ),
}