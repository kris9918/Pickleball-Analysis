import kaggle

kaggle.api.authenticate()

kaggle.api.dataset_download_files(
    "cakesofspan/pklmarts-competitive-pickleball-extracts", path="data/", unzip=True
)

kaggle.api.dataset_metadata(
    "cakesofspan/pklmarts-competitive-pickleball-extracts", path="data/"
)
