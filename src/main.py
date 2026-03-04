import argparse as arg
import sys
import logging 
from train import TrainCommand
from predict import PredictCommand
from config_log import setup_logging

def main():
    setup_logging()
    parser = arg.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command", required=True)

    # ---- TRAIN ----
    parser_train = subparsers.add_parser("train")
    parser_train.add_argument("--config", required=True)
    parser_train.add_argument("--base_dir", required=True)
    parser_train.add_argument("--filename", required=True)

    # ---- PREDICT ----
    parser_predict = subparsers.add_parser("predict")
    parser_predict.add_argument("--base_dir", required=True)
    parser_predict.add_argument("--filename", required=True)
    parser_predict.add_argument("--input", required=True)
    parser_predict.add_argument("--output", required=True)

    args = parser.parse_args()

    if args.command == "train":
        TrainCommand(args).run()
    elif args.command == "predict":
        PredictCommand(args).run()

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        logging.exception("Unhandled error occurred")
        sys.exit(1)