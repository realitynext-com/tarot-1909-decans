# Tarot 1909: the 36 decan cards, cleaned up

The cards 2 to 10 of Wands, Cups, Swords and Pentacles, drawn by Pamela Colman Smith (1878–1951) for the deck
first published in 1909. These are the 36 cards that astrology ties to the decans of the zodiac.
This is not a full 78-card deck.

| | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| **Wands** | <a href="cards/wands-02.jpg"><img src="cards/wands-02.jpg" width="80" alt="2 of Wands"></a> | <a href="cards/wands-03.jpg"><img src="cards/wands-03.jpg" width="80" alt="3 of Wands"></a> | <a href="cards/wands-04.jpg"><img src="cards/wands-04.jpg" width="80" alt="4 of Wands"></a> | <a href="cards/wands-05.jpg"><img src="cards/wands-05.jpg" width="80" alt="5 of Wands"></a> | <a href="cards/wands-06.jpg"><img src="cards/wands-06.jpg" width="80" alt="6 of Wands"></a> | <a href="cards/wands-07.jpg"><img src="cards/wands-07.jpg" width="80" alt="7 of Wands"></a> | <a href="cards/wands-08.jpg"><img src="cards/wands-08.jpg" width="80" alt="8 of Wands"></a> | <a href="cards/wands-09.jpg"><img src="cards/wands-09.jpg" width="80" alt="9 of Wands"></a> | <a href="cards/wands-10.jpg"><img src="cards/wands-10.jpg" width="80" alt="10 of Wands"></a> |
| **Cups** | <a href="cards/cups-02.jpg"><img src="cards/cups-02.jpg" width="80" alt="2 of Cups"></a> | <a href="cards/cups-03.jpg"><img src="cards/cups-03.jpg" width="80" alt="3 of Cups"></a> | <a href="cards/cups-04.jpg"><img src="cards/cups-04.jpg" width="80" alt="4 of Cups"></a> | <a href="cards/cups-05.jpg"><img src="cards/cups-05.jpg" width="80" alt="5 of Cups"></a> | <a href="cards/cups-06.jpg"><img src="cards/cups-06.jpg" width="80" alt="6 of Cups"></a> | <a href="cards/cups-07.jpg"><img src="cards/cups-07.jpg" width="80" alt="7 of Cups"></a> | <a href="cards/cups-08.jpg"><img src="cards/cups-08.jpg" width="80" alt="8 of Cups"></a> | <a href="cards/cups-09.jpg"><img src="cards/cups-09.jpg" width="80" alt="9 of Cups"></a> | <a href="cards/cups-10.jpg"><img src="cards/cups-10.jpg" width="80" alt="10 of Cups"></a> |
| **Swords** | <a href="cards/swords-02.jpg"><img src="cards/swords-02.jpg" width="80" alt="2 of Swords"></a> | <a href="cards/swords-03.jpg"><img src="cards/swords-03.jpg" width="80" alt="3 of Swords"></a> | <a href="cards/swords-04.jpg"><img src="cards/swords-04.jpg" width="80" alt="4 of Swords"></a> | <a href="cards/swords-05.jpg"><img src="cards/swords-05.jpg" width="80" alt="5 of Swords"></a> | <a href="cards/swords-06.jpg"><img src="cards/swords-06.jpg" width="80" alt="6 of Swords"></a> | <a href="cards/swords-07.jpg"><img src="cards/swords-07.jpg" width="80" alt="7 of Swords"></a> | <a href="cards/swords-08.jpg"><img src="cards/swords-08.jpg" width="80" alt="8 of Swords"></a> | <a href="cards/swords-09.jpg"><img src="cards/swords-09.jpg" width="80" alt="9 of Swords"></a> | <a href="cards/swords-10.jpg"><img src="cards/swords-10.jpg" width="80" alt="10 of Swords"></a> |
| **Pentacles** | <a href="cards/pentacles-02.jpg"><img src="cards/pentacles-02.jpg" width="80" alt="2 of Pentacles"></a> | <a href="cards/pentacles-03.jpg"><img src="cards/pentacles-03.jpg" width="80" alt="3 of Pentacles"></a> | <a href="cards/pentacles-04.jpg"><img src="cards/pentacles-04.jpg" width="80" alt="4 of Pentacles"></a> | <a href="cards/pentacles-05.jpg"><img src="cards/pentacles-05.jpg" width="80" alt="5 of Pentacles"></a> | <a href="cards/pentacles-06.jpg"><img src="cards/pentacles-06.jpg" width="80" alt="6 of Pentacles"></a> | <a href="cards/pentacles-07.jpg"><img src="cards/pentacles-07.jpg" width="80" alt="7 of Pentacles"></a> | <a href="cards/pentacles-08.jpg"><img src="cards/pentacles-08.jpg" width="80" alt="8 of Pentacles"></a> | <a href="cards/pentacles-09.jpg"><img src="cards/pentacles-09.jpg" width="80" alt="9 of Pentacles"></a> | <a href="cards/pentacles-10.jpg"><img src="cards/pentacles-10.jpg" width="80" alt="10 of Pentacles"></a> |

## Download

- `cards/`: JPEG, 1512 px wide.
- Full size PNG with transparent corners, about 3024 px wide: see the Releases page.

## What was done

Each card was made from the public domain scan on
[Wikimedia Commons](https://commons.wikimedia.org/wiki/Category:Rider-Waite_tarot_deck)
(files `RWS1909 - <Suit> <number>.jpeg`):

1. enlarged with [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) (model `realesrgan-x4plus-anime`), a neural network;
2. yellowed paper turned warm white, contrast adjusted, margins outside the printed frame cut off;
3. a new card frame added.

Nothing was redrawn. A neural upscaler can still change very fine texture: for study of the originals use the scans.
The script is in `scripts/`.

## Licence

[CC0 1.0](LICENSE): use it for anything, no permission or credit needed. The original drawings and the scans are
in the public domain.

If you like to say where the files came from, this line is enough:

> Cards: Pamela Colman Smith, 1909; restoration by [realitynext.com](https://realitynext.com)
