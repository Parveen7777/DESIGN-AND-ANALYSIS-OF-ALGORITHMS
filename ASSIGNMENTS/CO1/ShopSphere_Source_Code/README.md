# ShopSphere Scalability Audit (CSA0607 CO1)
PARVEEN (192462005)

Needs Python 3.8 or newer. No extra packages.

    python main.py                  # run the whole audit
    python -m unittest -v           # run the tests

Run both commands inside the ShopSphere folder (use python3 on Linux/Mac).

    main.py      single entry point
    modules/     M1-M5, report bound, scalability decision
    utils/       sample data creation and loading
    data/        products.csv (generated sample data)
    tests/       unit tests
