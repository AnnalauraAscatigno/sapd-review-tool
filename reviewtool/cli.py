import argparse
import sys

from reviewtool.config import load_config
from reviewtool.duplicates import Deduplicator, DoiStrategy, TitleStrategy
from reviewtool.importer import Importer
from reviewtool.storage import load_records, save_records


class Cli:
    def __init__(self, config):
        self.importer = Importer()
        self.deduplicator = Deduplicator([DoiStrategy(), TitleStrategy(config["title_threshold"])])

    def import_files(self, paths, output):
        records = self.importer.import_files(paths)
        save_records(output, records)
        return len(records)

    def remove_duplicates(self, input_path, output):
        records = load_records(input_path)
        kept, removed = self.deduplicator.remove_duplicates(records)
        save_records(output, kept)
        return len(records), len(removed)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="reviewtool", description="Tool to support a systematic review")
    parser.add_argument("--config", default="config.json", help="settings file")
    commands = parser.add_subparsers(dest="command", required=True)

    import_parser = commands.add_parser("import", help="import BibTeX, RIS and CSV files")
    import_parser.add_argument("files", nargs="+", help="files exported from the databases")
    import_parser.add_argument("--output", default="data/records.json")

    dedup_parser = commands.add_parser("dedup", help="remove the duplicates")
    dedup_parser.add_argument("--input", default="data/records.json")
    dedup_parser.add_argument("--output", default="data/deduplicated.json")

    args = parser.parse_args(argv)
    try:
        cli = Cli(load_config(args.config))
        if args.command == "import":
            count = cli.import_files(args.files, args.output)
            print(f"Imported {count} records into {args.output}")
        else:
            total, removed = cli.remove_duplicates(args.input, args.output)
            print(f"Records: {total}. Duplicates removed: {removed}. Records kept: {total - removed}")
    except (FileNotFoundError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0