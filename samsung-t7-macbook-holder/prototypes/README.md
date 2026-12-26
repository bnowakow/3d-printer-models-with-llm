# Cable cap fit test

RedWizard's cap relies on friction in a closed case. The [holder](../README.md) is open at the front, so that cap barely grips. These are the tighter versions. **Cap 1 is now the standard cap,** [t7-cable-cap.stl](../t7-cable-cap.stl).

![Four cable caps with one to four dots on the inner end, the fourth with small ribs on its round ends](cap-fit-test.png)

| Dots | Extra on every side | Plug width | File |
| --- | --- | --- | --- |
| None (original) | 0 mm | 57.8 mm | [t7-cable-cap.stl](../not-working/t7-cable-cap.stl) of the earlier design |
| **1 (standard)** | 0.15 mm | 58.1 mm | [t7-cable-cap.stl](../t7-cable-cap.stl) |
| 2 | 0.30 mm | 58.4 mm | [cap-fit-2.stl](cap-fit-2.stl) |
| 3 | 0.45 mm | 58.7 mm | [cap-fit-3.stl](cap-fit-3.stl) |
| 4 | 0.15 mm, plus 0.4 mm ribs on the round ends | 58.9 mm over the ribs | [cap-fit-4.stl](cap-fit-4.stl) |

[t7-cap-fit-test-A1-mini.3mf](t7-cap-fit-test-A1-mini.3mf) prints four tighter, full-size caps on one plate, without pauses. They fit a holder that is already printed.

Try them in the order 1, 2, 4, 3, without the drive. Pick the first one that stays in when you shake the holder and tug lightly on a plugged-in cable. Stop if the side rails spread or turn white. The ribs on cap 4 flatten a little the first time, so push it in once and then judge it.

To use another size, change `CAP_EXTRA` in [make-holder.py](../make-holder.py). [make-cap-test.py](make-cap-test.py) builds the caps and their project.

Based on RedWizard's model, CC BY-NC-SA 4.0. See [LICENSE.md](../LICENSE.md).
