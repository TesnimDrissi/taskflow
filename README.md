# TaskFlow

Gestionnaire de tâches en ligne de commande (Python), mini-projet Git/GitHub .

## Installation
```
git clone https://github.com/TesnimDrissi/taskflow.git
cd taskflow
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
```

## Utilisation
```
python -m taskflow.cli add "Réviser Git" --priority haute
python -m taskflow.cli list [--pending]
python -m taskflow.cli done 1
python -m taskflow.cli delete 1
python -m taskflow.cli search git
python -m taskflow.cli stats
```

## Tests
```
python -m pytest -q
```