import os
from collections import Counter

from torch.utils.data import DataLoader
from torchvision import transforms

from utils.dataset import build_pairs, PairsDataset


def create_dataloaders(
    data_root,
    batch_size=8,
    image_size=256,
    val_frac=0.1,
    seed=42,
    rebuild_pairs=True):
    
    pairs_path = os.path.join(data_root, "pairs.csv")

    if rebuild_pairs or not os.path.exists(pairs_path):
        build_pairs(data_root, pairs_path, val_frac=val_frac, seed=seed)

    transform = transforms.Compose([
        transforms.Resize((image_size, image_size)),
        transforms.ToTensor()])

    train_dataset = PairsDataset(pairs_path, split="train", transform=transform)
    val_dataset = PairsDataset(pairs_path, split="val", transform=transform)
    test_dataset = PairsDataset(pairs_path, split="test", transform=transform)

    organ_counts = Counter(train_dataset.organs)
    print("Organ counts in training set:")
    for organ, count in sorted(organ_counts.items()):
        print(f"  {organ}: {count}")

    train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True)

    val_loader = DataLoader(val_dataset, batch_size=batch_size, shuffle=False)
    test_loader = DataLoader(test_dataset, batch_size=batch_size, shuffle=False)

    return (
        train_loader,
        val_loader,
        test_loader,
        train_dataset,
        val_dataset,
        test_dataset)