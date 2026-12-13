# telemetry-counter-reset-receipt

## Français

Identifier les remises à zéro ambiguës dans une série de télémétrie.

Données fictives ; aucun accès réseau ni secret requis.

```sh
python -m telemetry_counter_reset_receipt examples/demo.json --lang fr
python -m unittest discover -s tests -v
```

### Méthode et différence

Identifier les remises à zéro ambiguës dans une série de télémétrie

### Limites

Diagnostic local sur données fournies et bornées.

### Validation

Tests de domaine, cas limites et interface FR/EN/ES. La CI teste Python 3.11/3.13 et exécute la wheel installée hors du checkout. JSON conserve les identifiants techniques et les données fournis. Erreur d’entrée : code de sortie 2.

## English

Identify ambiguous resets in a telemetry counter series.

Synthetic data; no network access or secret required.

```sh
python -m telemetry_counter_reset_receipt examples/demo.json --lang en
python -m unittest discover -s tests -v
```

### Method and difference

Identify ambiguous resets in a telemetry counter series

### Limits

Local diagnostic on bounded supplied data.

### Validation

Domain tests, boundary cases and FR/EN/ES interface. CI tests Python 3.11/3.13 and runs the installed wheel outside the checkout. JSON preserves technical identifiers and supplied data. Invalid input exits with code 2.

## Español

Identificar reinicios ambiguos en una serie de telemetría.

Datos sintéticos; no requiere red ni secretos.

```sh
python -m telemetry_counter_reset_receipt examples/demo.json --lang es
python -m unittest discover -s tests -v
```

### Método y diferencia

Identificar reinicios ambiguos en una serie de telemetría

### Límites

Diagnóstico local con datos proporcionados y acotados.

### Validación

Pruebas de dominio, casos límite e interfaz FR/EN/ES. CI prueba Python 3.11/3.13 y ejecuta la wheel instalada fuera del repositorio. JSON conserva identificadores técnicos y datos proporcionados. Entrada inválida termina con código 2.

## Sources / Fuentes

- https://ccsds.org/publications/
