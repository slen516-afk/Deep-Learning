import os
import torch
from loguru import logger
import numpy as np

if __name__ == "__main__":
    logger.info(f"Pytorch Version={torch.__version__}")
    logger.info(f"CUDA availability={torch.cuda.is_available()}")

    a = np.arange(9)
    a = torch.tensor(a, device="cuda")
    b = torch.tensor([5] * 9, device="cuda:0")  # cuda:0=gpu的第0顆

    logger.info(f"tensor a={a}")
    logger.info(f"tensor b={b}")
    logger.info(f"tensor a+b={a+b}")
