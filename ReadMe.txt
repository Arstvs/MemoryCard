Hallgató:
Szabó Patrik [KFAVQH] MN: SZP

Ez egy egyszerű memóriajáték, 4x4-es táblán kell emoji-kat párosítani.
Kezdéskor minden kártya ?-jelet mutat felfedés után pedig egy emoji bújik a kártya alatt, aminek a párját keressük.
Ha a két felfordított kártya azonos, zöldre változnak és felfordítva maradnak Ha nem egyeznek visszafordulnak.
Van egy új játék gomb. Ha minden párt megtaláltál felugrik egy Nyertél felirat.


main.py a Program indító fájlja. Itt jön létre az "app" ami futtatja a játékot.
A gui kezeli az ablakokat, gombokat, létrehozza a root ablakot.
a game_szp.py  Tartalmazza a játék logikáját, a létrehozott táblát feltölti kártyákkal, és ellenörzi a párokat.
cards_szp.py Definiálja a kártyákat. A kártyák tartalmát, állapotát, és hogy párosítva vannak-e.

