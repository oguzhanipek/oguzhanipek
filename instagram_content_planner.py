#!/usr/bin/env python3
"""Basit bir Instagram içerik planlama aracı (CLI)."""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass
from datetime import date, datetime
from pathlib import Path
from typing import List

DEFAULT_DB = Path("content_plan.json")


@dataclass
class ContentItem:
    plan_date: str
    platform: str
    content_type: str
    theme: str
    caption_hook: str
    cta: str
    status: str = "taslak"


def load_items(db_path: Path) -> List[ContentItem]:
    if not db_path.exists():
        return []

    raw = json.loads(db_path.read_text(encoding="utf-8"))
    return [ContentItem(**item) for item in raw]


def save_items(db_path: Path, items: List[ContentItem]) -> None:
    payload = [asdict(item) for item in items]
    db_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")


def valid_date(value: str) -> str:
    try:
        datetime.strptime(value, "%Y-%m-%d")
    except ValueError as exc:
        raise argparse.ArgumentTypeError("Tarih formatı YYYY-AA-GG olmalı") from exc
    return value


def add_item(args: argparse.Namespace) -> None:
    db_path = Path(args.db)
    items = load_items(db_path)

    item = ContentItem(
        plan_date=args.date,
        platform=args.platform,
        content_type=args.type,
        theme=args.theme,
        caption_hook=args.hook,
        cta=args.cta,
        status=args.status,
    )

    items.append(item)
    items.sort(key=lambda x: x.plan_date)
    save_items(db_path, items)
    print(f"✅ Eklendi: {item.plan_date} | {item.content_type} | {item.theme}")


def list_items(args: argparse.Namespace) -> None:
    db_path = Path(args.db)
    items = load_items(db_path)

    if args.status:
        items = [item for item in items if item.status == args.status]

    if not items:
        print("Henüz planlanmış içerik yok.")
        return

    print("\n📅 İçerik Planı")
    print("-" * 90)
    print(f"{'Tarih':<12} {'Tür':<12} {'Tema':<25} {'Durum':<12} {'CTA'}")
    print("-" * 90)

    for item in items:
        print(
            f"{item.plan_date:<12} {item.content_type:<12} {item.theme[:24]:<25} "
            f"{item.status:<12} {item.cta}"
        )


def suggest_week(args: argparse.Namespace) -> None:
    start = date.fromisoformat(args.start_date)
    template = [
        ("Pazartesi", "reel", "Eğitici mini ipucu", "Bu hatayı yapıyor musun?"),
        ("Salı", "story", "Soru-cevap", "Bugün bunu konuşalım"),
        ("Çarşamba", "carousel", "Adım adım anlatım", "Kaydetmelik içerik geliyor"),
        ("Perşembe", "reel", "Önce/sonra dönüşüm", "Sonuçlar şaşırtıcı"),
        ("Cuma", "story", "Anket", "Sen olsan hangisini seçerdin?"),
        ("Cumartesi", "post", "Topluluk içeriği", "Topluluğumuzdan bir başarı hikayesi"),
        ("Pazar", "reel", "Haftalık özet", "Bu haftadan öne çıkanlar"),
    ]

    print("\n🧠 Haftalık öneri planı")
    print("-" * 90)

    for i, (day_name, content_type, theme, hook) in enumerate(template):
        plan_day = start.toordinal() + i
        plan_date = date.fromordinal(plan_day).isoformat()
        print(f"{day_name:<10} {plan_date} | {content_type:<8} | {theme:<30} | Hook: {hook}")


def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Instagram için içerik planı oluşturma ve takip aracı"
    )
    parser.add_argument("--db", default=str(DEFAULT_DB), help="Veri dosyası yolu (JSON)")

    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("ekle", help="Yeni içerik kaydı ekle")
    add_parser.add_argument("--date", required=True, type=valid_date, help="Plan tarihi (YYYY-AA-GG)")
    add_parser.add_argument("--platform", default="instagram", help="Platform adı")
    add_parser.add_argument("--type", required=True, choices=["reel", "story", "post", "carousel"])
    add_parser.add_argument("--theme", required=True, help="İçerik teması")
    add_parser.add_argument("--hook", required=True, help="Açılış cümlesi")
    add_parser.add_argument("--cta", required=True, help="Call-to-action")
    add_parser.add_argument(
        "--status",
        default="taslak",
        choices=["taslak", "hazır", "paylaşıldı"],
        help="İçeriğin mevcut durumu",
    )
    add_parser.set_defaults(func=add_item)

    list_parser = subparsers.add_parser("liste", help="Planı listele")
    list_parser.add_argument("--status", choices=["taslak", "hazır", "paylaşıldı"])
    list_parser.set_defaults(func=list_items)

    suggest_parser = subparsers.add_parser("oner", help="Haftalık örnek plan üret")
    suggest_parser.add_argument(
        "--start-date",
        type=valid_date,
        default=date.today().isoformat(),
        help="Hafta başlangıç tarihi (YYYY-AA-GG)",
    )
    suggest_parser.set_defaults(func=suggest_week)

    return parser


def main() -> None:
    parser = create_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
