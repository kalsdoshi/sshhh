EXP 5 - SCISPACY SETUP (mtsamples.csv is included)

scispaCy 0.6.2 needs numpy < 2 and spaCy < 3.9, so use a separate environment:

  python -m venv nerenv
  nerenv\Scripts\activate            (Windows)   |   source nerenv/bin/activate   (Linux/macOS)
  pip install scispacy==0.6.2 pandas notebook ipykernel
  pip install https://s3-us-west-2.amazonaws.com/ai2-s2-scispacy/releases/v0.5.4/en_core_sci_sm-0.5.4.tar.gz
  pip install https://s3-us-west-2.amazonaws.com/ai2-s2-scispacy/releases/v0.5.4/en_core_sci_md-0.5.4.tar.gz
  pip install https://s3-us-west-2.amazonaws.com/ai2-s2-scispacy/releases/v0.5.4/en_ner_bc5cdr_md-0.5.4.tar.gz
  python -m ipykernel install --user --name nerenv

Then open exp5.ipynb and choose the "nerenv" kernel.

If the exam PC has no internet: download the three .tar.gz files beforehand and install them with
  pip install en_core_sci_sm-0.5.4.tar.gz   (etc.)
