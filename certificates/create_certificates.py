import asyncio
import logging
import subprocess
from _datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

certificates_logger = logging.getLogger(__name__)


def get_today_date_str() -> tuple[str, str]:
    months = [
        "ЯНВАРЯ", "ФЕВРАЛЯ", "МАРТА", "АПРЕЛЯ", "МАЯ", "ИЮНЯ",
        "ИЮЛЯ", "АВГУСТА", "СЕНТЯБРЯ", "ОКТЯБРЯ", "НОЯБРЯ", "ДЕКАБРЯ"
    ]

    berlin_tz = ZoneInfo("Europe/Berlin")
    date = datetime.now(berlin_tz)

    return f"{date.day} {months[date.month - 1]}", f"{date.year} года"


async def create_certificates(name: str | None, tag: str, certificate_type: str) -> str:
    certificates_logger.info(f"Generating {certificate_type} certificate for {name} {tag}")
    date_str, year_str = get_today_date_str()

    tex_file = f"/tmp/latex/{certificate_type}_{tag}.tex"
    print_tag = tag.replace("_", r"\_")
    if name:
        recipient_line = rf"\newcommand{{\Recipient}}{{{name} {print_tag}}}" "\n"
    else:
        recipient_line = rf"\newcommand{{\Recipient}}{{{print_tag}}}" "\n"
    content = (recipient_line +
               rf"\newcommand{{\DateDay}}{{{date_str}}}" "\n" +
               rf"\newcommand{{\DateYear}}{{{year_str}}}" "\n" +
               rf"\input{{./{certificate_type}.tex}}")

    await asyncio.to_thread(Path(tex_file).write_text, content, encoding="utf-8")
    command = [
        "docker", "exec", "latex", "latexmk", "-pdf",
        "-output-directory=/tmp/latex",
        f"-jobname={certificate_type}_{tag}",
        f"/tmp/latex/{certificate_type}_{tag}.tex",
    ]

    process = await asyncio.create_subprocess_exec(
        *command,
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE,
    )
    stdout, stderr = await process.communicate()

    if process.returncode != 0:
        raise subprocess.CalledProcessError(
            process.returncode,
            process.args,
            output=stdout,
            stderr=stderr,
        )
    return f"{certificate_type}_{tag}.pdf"
