import os
import csv
import random
from collections import defaultdict

from PIL import Image
from torch.utils.data import Dataset


def build_pairs(root_dir, pairs_path, val_frac=0.1, seed=42):
    random.seed(seed)

    test_pairs = []
    train_pool_by_organ = defaultdict(list)

    for split_folder, bucket in [("testing", "test"), ("training", "trainpool")]:
        split_path = os.path.join(root_dir, split_folder)
        if not os.path.isdir(split_path):
            continue

        for organ in os.listdir(split_path):
            organ_path = os.path.join(split_path, organ)
            if not os.path.isdir(organ_path):
                continue

            files = os.listdir(organ_path)
            af_files = [f for f in files if "AF" in f]

            for af_file in af_files:
                he_file = af_file.replace("AF", "HE")
                af_path = os.path.join(organ_path, af_file)
                he_path = os.path.join(organ_path, he_file)

                if not os.path.exists(he_path):
                    continue

                if bucket == "test":
                    test_pairs.append((af_path, he_path, organ))
                else:
                    train_pool_by_organ[organ].append((af_path, he_path))

    train_pairs = []
    val_pairs = []

    for organ, pairs in train_pool_by_organ.items():
        pairs = pairs[:]
        random.shuffle(pairs)
        n_val = int(len(pairs) * val_frac)
        val_pairs.extend([(af, he, organ) for af, he in pairs[:n_val]])
        train_pairs.extend([(af, he, organ) for af, he in pairs[n_val:]])

    os.makedirs(os.path.dirname(pairs_path), exist_ok=True)
    with open(pairs_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["af_path", "he_path", "organ", "split"])
        for af, he, organ in train_pairs:
            writer.writerow([af, he, organ, "train"])
        for af, he, organ in val_pairs:
            writer.writerow([af, he, organ, "val"])
        for af, he, organ in test_pairs:
            writer.writerow([af, he, organ, "test"])

    print(f"pairs written to {pairs_path}")
    print(f"  train: {len(train_pairs)}  val: {len(val_pairs)}  test: {len(test_pairs)}")

    return pairs_path


class PairsDataset(Dataset):

    def __init__(self, pairs_path, split, transform=None):
        self.transform = transform
        self.pairs = []
        self.organs = []

        with open(pairs_path, "r", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row["split"] != split:
                    continue
                self.pairs.append((row["af_path"], row["he_path"]))
                self.organs.append(row["organ"])

    def __len__(self):
        return len(self.pairs)

    def __getitem__(self, idx):
        af_path, he_path = self.pairs[idx]

        af_img = Image.open(af_path).convert("RGB")
        he_img = Image.open(he_path).convert("RGB")

        if self.transform:
            af_img = self.transform(af_img)
            he_img = self.transform(he_img)

        return af_img, he_img