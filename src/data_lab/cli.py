import argparse
import json
from pathlib import Path
from typing import Sequence

from data_lab.config import GeneratorConfig
from data_lab.generator import generate_offline_records, generate_stream_records


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Generate neutral data lab records.")
    parser.add_argument("mode", choices=("offline", "streaming"))
    parser.add_argument("--output", required=True)
    parser.add_argument("--records", type=int, default=100)
    parser.add_argument("--key-cardinality", type=int, default=20)
    parser.add_argument("--skew-factor", type=float, default=0.0)
    parser.add_argument("--duplicate-rate", type=float, default=0.0)
    parser.add_argument("--late-event-rate", type=float, default=0.0)
    parser.add_argument("--burst-multiplier", type=int, default=1)
    parser.add_argument("--seed", type=int, default=42)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    config = GeneratorConfig(
        seed=args.seed,
        record_count=args.records,
        key_cardinality=args.key_cardinality,
        skew_factor=args.skew_factor,
        duplicate_rate=args.duplicate_rate,
        late_event_rate=args.late_event_rate,
        burst_multiplier=args.burst_multiplier,
    )
    generator = (
        generate_offline_records if args.mode == "offline" else generate_stream_records
    )
    records = generator(config)
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as output:
        for record in records:
            output.write(json.dumps(record.to_dict(), ensure_ascii=False) + "\n")
    print(f"wrote {len(records)} records to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
