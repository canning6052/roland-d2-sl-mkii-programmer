# Contributing

Contributions are welcome, especially hardware test reports, verified D2
parameter mappings, documentation corrections and reproducible SL MkII
template-format findings.

## Safety and scope

- Treat `templates/production/v1.1.0/` as immutable.
- Put new template experiments in slot 31 by default.
- Use slot 32 only as a secondary test slot.
- Never target the SL MkII's special Template 33 area.
- Do not include Roland or Novation manuals in the repository.
- Do not claim a behavior is hardware-proven without identifying the tested
  hardware and result.

## Parameter changes

For every new Roland parameter, document:

1. the exact address;
2. the valid range;
3. the data encoding;
4. any discrete value meanings;
5. the official manual page or table used;
6. the real-hardware test result.

Never infer a parameter range from an adjacent address.

## Before opening a pull request

Run:

```bash
python tools/validate_repository.py
python -m unittest discover -s tests -v
```

Describe whether the change is only binary-validated or has also passed a
physical D2 + SL MkII test.
