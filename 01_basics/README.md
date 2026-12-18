# 🧱 Pydantic Basics — Bachon Wali Asaan Guide

> **Level:** Beginner se Intermediate (Pydantic v2)
> **Is project mein version:** Pydantic **2.14** · Python **3.14**
> **Pehle kya aana chahiye:** Python class, dictionary, list, aur function ki basic samajh

---

## 📚 Fehrist (Table of Contents)

- [Pydantic hai kya?](#-pydantic-hai-kya)
- [Pydantic ki history](#-pydantic-ki-history-kahani)
- [Kyun, kab aur kahan use karein](#-kyun-kab-aur-kahan-use-karein)
- [Faide aur nuksan](#️-faide-aur-nuksan)
- [Terminal commands](#-terminal-commands)
- [Files padhne ka sahi order](#️-files-padhne-ka-sahi-order)
- [Lessons 1 se 10](#1️⃣-basemodel--pehla-model-first_modelpy)
- [Pydantic ki dictionary (har lafz ka matlab)](#-pydantic-ki-dictionary--kaunsa-lafz-kya-hai)
- [Zaroori methods](#-zaroori-methods-jo-har-model-ke-paas-hoti-hain)
- [FastAPI ke saath Pydantic](#-fastapi-ke-saath-pydantic)
- [Code mein galtiyan](#️-code-mein-kuch-galtiyan-pydantic-v2-ke-hisaab-se)
- [Homework](#-homework)

---

## 🤔 Pydantic hai kya?

Socho tumhare school mein ek **gatekeeper (chowkidar)** hai.
Har bacha andar aane se pehle chowkidar check karta hai:

- Uniform pehna hai? ✅
- Bag hai? ✅
- Shoes kale hain? ✅

Agar kuch galat ho, to chowkidar **wahin rok deta hai**.

**Pydantic bhi yahi kaam karta hai — data ke liye.**
Jab koi data (jaise form ka data, API ka data) tumhare program mein aata hai, Pydantic check karta hai ke data sahi hai ya nahi. Galat ho to **error** de deta hai.

Pydantic teen kaam karta hai:

| Kaam | Matlab | Misaal |
|------|--------|--------|
| **Validation** (jaanch) | Data sahi hai ya nahi | `age = "abc"` ❌ |
| **Conversion / Coercion** (badalna) | Data ko sahi type mein badalna | `"25"` → `25` |
| **Serialization** (bahar bhejna) | Model ko wapas dict/JSON banana | `user.model_dump()` |

Yeh sab Python ke **type hints** (`name: str`, `age: int`) dekh kar hota hai — alag se koi rule likhne ki zaroorat nahi.

---

## 📜 Pydantic ki history (kahani)

| Saal | Kya hua |
|------|---------|
| **2017** | **Samuel Colvin** ne Pydantic banaya. Idea: Python ke type hints sirf "sajawat" na rahein, balke data ko **asal mein check** karein. |
| **2018** | **FastAPI** aaya (Sebastián Ramírez ne banaya), jo Pydantic par khada hai. Yahin se Pydantic bohat mashhoor hua. |
| **2019** | **Pydantic v1.0** release hua. |
| **2023** | **Pydantic v2** aaya — andar ka engine (`pydantic-core`) **Rust** mein dobara likha gaya, is liye v1 se **kai guna tez** hai. Kuch naam bhi badle (`regex` → `pattern`, `@validator` → `@field_validator`, `.dict()` → `.model_dump()`). |
| **Aaj** | Python ki sab se zyada download hone wali libraries mein se ek. FastAPI, LangChain, OpenAI aur Anthropic ke Python SDK waghera sab isay use karte hain. |

> ⚠️ Internet par purane tutorials mein **v1** ka code milega (`.dict()`, `@validator`, `regex=`). Hum **v2** use kar rahe hain — wahan se copy karo to dhyan se.

---

## 🎯 Kyun, kab aur kahan use karein

### Kyun?
Python khud type hints **check nahi karta**:
```python
def add(a: int, b: int):
    return a + b

add("2", "3")   # Python chup chaap "23" de dega — koi error nahi 😬
```
Pydantic ke saath galat data **foran pakda jata hai**, program ke andar ghus kar baad mein masla nahi banata.

### Kab?
Jab bhi data **bahar se** aaye aur tumhe us par bharosa na ho:
- User ne form bhara
- Kisi API se JSON aaya
- File (JSON, CSV) padhi
- `.env` file se settings padhi
- **LLM (AI) ka jawab** aaya aur tumhe usay ek fixed shakal mein chahiye

### Kab NAHI?
- Program ke **andar** ka chhota data jo tum khud bana rahe ho aur jo kabhi galat nahi hota → simple `dataclass` ya `dict` kaafi hai.
- Jahan har second lakhon objects ban rahe hon aur speed sab se zaroori ho.

### Kahan kahan use hota hai? 🌍

| Jagah | Kaise |
|-------|-------|
| **Web APIs (FastAPI)** | Request ka data check karna, response ki shakal tay karna, `/docs` page khud banana |
| **AI / LLM apps** | LLM se **structured output** lena (jaise JSON jo hamesha `name`, `price` de), tool/function calling ke schema banana — LangChain, PydanticAI, OpenAI/Anthropic SDKs |
| **Settings / Config** | `pydantic-settings` se `.env` file ki values check karna |
| **Data pipelines** | CSV/JSON ki har row check karna ke ganda data aage na jaye |
| **Web scraping** | Scrape kiya hua data saaf karke ek jaisi shakal mein rakhna |
| **CLI tools / scripts** | Config files padhna aur check karna |

---

## ⚖️ Faide aur nuksan

### ✅ Faide
1. **Galat data foran pakda jata hai** — aur error saaf batata hai kaunsa field, kyun galat hai.
2. **Kam code** — `if type(x) != int: ...` jaise checks khud nahi likhne padte.
3. **Khud-ba-khud conversion** — `"25"` → `25`, `"2026-01-01"` → `datetime`.
4. **Editor ki madad** — VS Code autocomplete deta hai (`user.` likho to fields dikhte hain).
5. **JSON Schema** — `Model.model_json_schema()` se schema ban jata hai (FastAPI docs aur LLM tools isi se bante hain).
6. **Tez** — v2 ka engine Rust mein hai.
7. **Bohat bada ecosystem** — FastAPI, AI libraries, sab isay samajhti hain.

### ❌ Nuksan
1. **Thoda slow** simple `dict` / `dataclass` ke muqable mein (kyunke har baar check hota hai).
2. **Seekhna padta hai** — validators, `mode='before'`, `model_rebuild()` waghera shuru mein confusing lagte hain.
3. **v1 → v2 ka farq** — purana code naye version par toot jata hai (`regex=` wala error is folder mein khud dekh lo).
4. **Conversion kabhi kabhi hairaan karta hai** — `"101"` chup chaap `101` ban jata hai. Agar yeh nahi chahiye to **strict mode** lagana padta hai:
   ```python
   from pydantic import BaseModel, ConfigDict

   class User(BaseModel):
       model_config = ConfigDict(strict=True)   # ab "101" error dega
       id: int
   ```
5. **Ek aur dependency** — project mein ek aur library aa jati hai.

### Pydantic vs doosre tareeqe

| Cheez | Data check karta hai? | Kab use karo |
|-------|----------------------|--------------|
| `dict` | ❌ | Bilkul chhota, temporary data |
| `dataclass` (Python built-in) | ❌ | Andar ka data, bharosa hai |
| `TypedDict` | ❌ (sirf editor ko hint) | Dict ki shakal batani ho |
| **Pydantic `BaseModel`** | ✅ | Bahar se aane wala data |

---

## 💻 Terminal commands

> Sab commands **VS Code ke terminal** (PowerShell) mein chalao. Terminal kholne ke liye: `Ctrl + `` ` (backtick).

### Project setup (sirf ek baar)
```powershell
uv init                  # naya project banao (pyproject.toml ban jati hai)
uv add pydantic          # pydantic install karo (FastAPI ke saath yeh pehle se aa jata hai)
uv add "fastapi[standard]"   # FastAPI + Pydantic + server sab ek saath
uv sync                  # kisi aur ka project clone kiya? sab packages install karo
```

### Folder mein aana jaana
```powershell
dir                      # is folder ki files dekho (Mac/Linux par: ls)
cd 01_basics             # 01_basics folder ke andar jao
cd ..                    # ek folder peeche jao
cls                      # terminal saaf karo (Mac/Linux par: clear)
```

### File chalana
```powershell
uv run python first_model.py        # 01_basics folder ke andar ho to
uv run python .\01_basics\first_model.py   # project ke main folder se
uv run python -i nested_model.py    # file chalao, phir Python khula rahe taake tum khud objects se khelo
                                    # (bahar aane ke liye: exit())
```

### Packages dekhna
```powershell
uv pip list                          # kaunse packages install hain
uv run python -c "import pydantic; print(pydantic.VERSION)"   # pydantic ka version
uv add <naam>                        # naya package
uv remove <naam>                     # package hatao
```

### FastAPI server
```powershell
uv run python -m fastapi dev class1.py    # server chalao (main folder se)
# Browser: http://127.0.0.1:8000        → app
# Browser: http://127.0.0.1:8000/docs   → khud bana hua docs page
# Rokne ke liye: Ctrl + C
```

> ⚠️ **Windows "Application Control policy has blocked this file" error?**
> Windows ka **Smart App Control** `.venv\Scripts` ki `.exe` files (jaise `fastapi.exe`) ko block karta hai.
> **Hal:** `.exe` ki jagah `python -m` use karo:
> - ❌ `uv run fastapi dev class1.py`
> - ✅ `uv run python -m fastapi dev class1.py`

### Aam errors aur unka hal

| Error | Matlab | Hal |
|-------|--------|-----|
| `ModuleNotFoundError: No module named 'FastAPI'` | Import ka naam galat (capital letters) | `from fastapi import FastAPI` — module ka naam **chhota** |
| `ModuleNotFoundError: No module named 'pydantic'` | Package install nahi ya `uv run` ke baghair chalaya | `uv add pydantic` aur `uv run python ...` |
| `No such command '.\class1.py'` | `dev` likhna bhool gaye | `uv run python -m fastapi dev class1.py` |
| `can't open file ... No such file or directory` | Galat folder mein ho | `dir` se dekho, `cd` se sahi folder mein jao |
| `ValidationError` | Data galat hai — Pydantic ne pakad liya 🎉 | Error padho: field ka naam aur wajah likhi hoti hai |
| File chali lekin **kuch nahi dikha** | File mein `print()` nahi hai | Aakhir mein `print(...)` lagao |

---

## 🗺️ Files padhne ka sahi order

| # | File | Kya seekho ge | Mushkil | Chalane par kya dikhega |
|---|------|---------------|---------|-------------------------|
| 1 | `first_model.py` | Pehla model banana | ⭐ | ❌ `ValidationError` (jaan boojh ke) |
| 2 | `product_model.py` | Default value | ⭐ | ✅ do products print |
| 3 | `field_example.py` | List, Dict, Optional | ⭐ | 🔇 kuch nahi (print nahi hai) |
| 4 | `nested_model.py` | Model ke andar model | ⭐⭐ | ✅ user print |
| 5 | `employee_model.py` | `Field()` se rules lagana | ⭐⭐ | ❌ `regex is removed` error (v1 code) |
| 6 | `field_validation.py` | Apna khud ka check banana | ⭐⭐ | ⚠️ sirf deprecation warning |
| 7 | `computed_property.py` | Khud-ba-khud calculate hone wali value | ⭐⭐ | ✅ `300.0` aur dict |
| 8 | `advance_validators.py` | Advanced checks | ⭐⭐⭐ | ⚠️ sirf deprecation warning |
| 9 | `advance_nested_model.py` | Bade nested models | ⭐⭐⭐ | 🔇 kuch nahi |
| 10 | `self_reference.py` | Model jo khud ko use kare | ⭐⭐⭐ | 🔇 kuch nahi |

> 💡 Jis file mein "kuch nahi" dikhta, us mein aakhir par `print(...)` laga ke dekho — ya `uv run python -i file.py` se chala ke khud objects banao.

---

## 1️⃣ `BaseModel` — Pehla Model (`first_model.py`)

**Misaal:** Ek **admission form** jisme khaane bane hote hain: Naam, Roll No, Active hai ya nahi.

```python
from pydantic import BaseModel

class User(BaseModel):
    id: int          # sirf number
    name: str        # sirf text
    is_active: bool  # True ya False
```

- `BaseModel` se class banao → woh ek "form" ban jati hai.
- `id: int` ka matlab: is khaane mein **number** hi aana chahiye.

Pydantic thoda samajhdar bhi hai: agar tum `'101'` (text) do to woh use `101` (number) bana deta hai.
Lekin `'101a'` do to **error** aayega, kyunke `101a` number nahi hai. 🚫

> 📝 File mein `'101a'` jaan boojh ke likha hai — run karo aur error dekho!

**Kab use karein?** Jab bhi bahar se data aaye (user, API, file) aur check karna ho.

---

## 2️⃣ Default Value (`product_model.py`)

**Misaal:** Canteen mein agar tum na batao, to chai mein **cheeni default** daal di jati hai.

```python
class Product(BaseModel):
    id: int
    name: str
    price: float
    in_stock: bool = True   # na batao to True
```

- `in_stock` na do → khud `True` ho jayega ✅
- `id` aur `price` na do → **error** ❌ (kyunke unki default value nahi)

> 📝 File mein `product_three = Product(name="keyboard")` comment (`#`) kiya hua hai. `#` hata ke chalao — `id` aur `price` ka error aayega. Yahi seekhna hai.

**Kab use karein?** Jab koi cheez aksar ek jaisi hoti ho aur user ko baar baar na batani pade.

---

## 3️⃣ List, Dict, Optional (`field_example.py`)

**Misaal:** Shopping cart 🛒

| Type | Matlab | Misaal |
|------|--------|--------|
| `List[str]` | Cheezon ki **line** | `["Laptop", "Mouse"]` |
| `Dict[str, int]` | **Naam → number** ki jodi | `{"mouse": 2}` |
| `Optional[str] = None` | Ho bhi sakta hai, **na bhi** | Blog ki photo — zaroori nahi |

```python
cart = Cart(**cart_data)
```

`**` ka matlab: dictionary ko khol ke andar ki cheezein model ko de do.

**Kab use karein?**
- `List` → jab bohat saari cheezein hon (items, tags)
- `Dict` → jab har cheez ke saath ek value ho (item → quantity)
- `Optional` → jab field zaroori na ho

> 💡 **Naya tareeqa (Python 3.9+ / 3.10+):** `typing` import karne ki zaroorat nahi:
>
> | Purana | Naya |
> |--------|------|
> | `List[str]` | `list[str]` |
> | `Dict[str, int]` | `dict[str, int]` |
> | `Optional[str]` | `str \| None` |
> | `Union[A, B]` | `A \| B` |
>
> Dono kaam karte hain. Hum Python 3.14 par hain, is liye naya tareeqa bhi chalega.

---

## 4️⃣ Nested Model — Dabbe ke andar Dabba (`nested_model.py`)

**Misaal:** Ek **lunch box** ke andar ek **chhota dabba** (chutney ka). 🍱

```python
class Address(BaseModel):
    street: str
    city: str
    postal_code: str

class User(BaseModel):
    id: int
    name: str
    address: Address   # 👈 model ke andar model
```

Tum address ko **dictionary** ki shakal mein bhi de sakte ho — Pydantic khud use `Address` bana deta hai. Kamaal hai na! ✨

**Kab use karein?** Jab data ke andar aur data ho — jaise User ka Address, Order ke Items.

---

## 5️⃣ `Field()` — Rules Lagana (`employee_model.py`)

**Misaal:** Jhoole pe likha hota hai — *"Sirf 5 se 12 saal ke bache"*. Yeh ek **rule** hai.

```python
name: str = Field(..., min_length=3, max_length=50)
salary: float = Field(..., ge=10000)
age: int = Field(..., ge=0, le=150)
email: str = Field(..., pattern=r'^\S+@\S+\.\S+$')   # v2 mein "pattern", "regex" nahi
```

| Rule | Matlab |
|------|--------|
| `...` | Yeh field **zaroori** hai |
| `default=` | Na diya to yeh value |
| `min_length` / `max_length` | Text (ya list) kitna chhota / bada ho sakta hai |
| `ge` | **G**reater than or **E**qual (≥) |
| `le` | **L**ess than or **E**qual (≤) |
| `gt` / `lt` | Sirf bada (>) / sirf chhota (<) |
| `pattern` | Text ek khaas **regex** shakal ka ho (email, phone) |
| `description` | Field ka taaruf (documentation ke liye) |
| `examples` | Misaalein — **list** honi chahiye: `examples=["Ali"]` |
| `alias` | Bahar ke data mein field ka naam alag ho: `Field(alias="userName")` |

**Kab use karein?** Jab simple rules lagane hon — umar, length, minimum salary waghera.

---

## 6️⃣ Apna Check Banana — Validators (`field_validation.py`)

**Misaal:** Teacher ka apna rule: *"Homework mein kam az kam 4 lines honi chahiye."* Yeh rule `Field()` mein nahi milta, to **khud likhna** padta hai.

### `@field_validator` — ek khaane ko check karna
```python
@field_validator('username')
@classmethod
def username_length(cls, v):
    if len(v) < 4:
        raise ValueError("Username must be at least 4 characters")
    return v   # 👈 hamesha value wapas karo!
```

### `@model_validator` — poore form ko check karna
Password aur Confirm Password **dono** ko mila ke dekhna hai — ek khaana kaafi nahi.
```python
@model_validator(mode='after')
def password_match(self):
    if self.password != self.confirm_password:
        raise ValueError("Password do not match")
    return self
```

| Kab kaunsa? | |
|---|---|
| Sirf **ek** field check karni ho | `@field_validator` |
| **Do ya zyada** fields ko aapas mein compare karna ho | `@model_validator` |

---

## 7️⃣ Computed Field — Khud Calculate (`computed_property.py`)

**Misaal:** Dukan wala calculator — tum sirf **price** aur **quantity** batao, **total** woh khud bata deta hai. 🧮

```python
@computed_field
@property
def total_amount(self) -> float:
    return self.nights * self.rate_per_night
```

- Tum `total_amount` khud nahi dete — woh **khud ban jata hai**.
- `model_dump()` karo to yeh bhi output mein aata hai.

**Kab use karein?** Jab koi value doosri values se nikalti ho (total, age from birthdate, full name).

---

## 8️⃣ Advanced Validators (`advance_validators.py`)

| Class | Kya karti hai | Misaal |
|-------|---------------|--------|
| `Person` | Naam **Capital** se shuru hona chahiye | `"ali"` ❌ `"Ali"` ✅ |
| `User` | Email ko **saaf** karti hai (chhote huroof, spaces hatao) | `" ALI@X.COM "` → `"ali@x.com"` |
| `Product` | `mode='before'` — check se **pehle** `"$4.44"` ko `4.44` banati hai | Data ko pehle dhona, phir check |
| `DateRange` | End date, start date ke **baad** honi chahiye | Chhutti ka form 📅 |

**`mode='before'` vs `mode='after'`:**
- **before** = Pydantic ke check se **pehle** (kacha data saaf karne ke liye) 🧽
- **after** = Pydantic ke check ke **baad** (sahi type mil chuki, ab rule check karo) ✅

> ⚠️ Validator sirf check nahi karta — value **badal** bhi sakta hai (jaise email lowercase karna).

---

## 9️⃣ Bade Nested Models (`advance_nested_model.py`)

**Misaal:** Russian doll 🪆 — gudiya ke andar gudiya ke andar gudiya.

```
Organization
 └── Address
      └── City
           └── State
                └── Country
```

Naye cheezein:
- `Optional[Company] = None` → Employee ki company ho bhi sakti hai, na bhi.
- `List[Union[TextContent, ImageContent]]` → Article ke sections mein **text bhi** ho sakta hai aur **image bhi**. `Union` = "yeh **ya** woh".

**Kab use karein?** Real projects mein — jaise blog (text + images), company ki branches.

---

## 🔟 Self Reference — Model jo khud ko use kare (`self_reference.py`)

**Misaal:** YouTube comments 💬 — comment pe reply, reply pe reply, phir uspe bhi reply...

```python
class Comment(BaseModel):
    id: int
    content: str
    replies: Optional[List['Comment']] = None   # 👈 Comment ke andar Comment

Comment.model_rebuild()
```

- `'Comment'` **quotes** mein kyun? Kyunke jab yeh line likhi ja rahi hai, `Comment` class abhi poori bani nahi. Isay **forward reference** kehte hain.
- `model_rebuild()` Pydantic ko kehta hai: *"Ab class ban gayi, ab dobara samjho."*

**Kab use karein?** Tree jaisi cheezon mein — comments, folders ke andar folders, family tree.

---

## 📖 Pydantic ki dictionary — kaunsa lafz kya hai

Har lafz ka **matlab**, **kyun** hai, aur **kab** use karna hai:

| Lafz | Matlab | Kyun / Kab use karo |
|------|--------|---------------------|
| `BaseModel` | Pydantic ki "maa class" — is se apni class banao | Har us data ke liye jise check karna ho |
| **Model** | `BaseModel` se bani class (jaise `User`) | Data ki shakal (form) batane ke liye |
| **Instance / object** | Model se bana asli data: `user = User(...)` | Jab asal value chahiye |
| **Field** | Model ka ek khaana (`name`, `age`) | Har property jo data mein ho |
| **Type hint** | `: int`, `: str` — batata hai kis qisam ka data | Har field par — isi se Pydantic check karta hai |
| **Validation** | Data ki jaanch | Khud hota hai jab object banta hai |
| **Coercion** | Data ko sahi type mein badalna (`"5"` → `5`) | Khud hota hai; na chahiye to strict mode |
| `ValidationError` | Pydantic ka error jab data galat ho | `try/except` mein pakdo |
| `Field()` | Field par rules / extra info lagana | Limits (`ge`, `max_length`), description, alias |
| `...` (Ellipsis) | `Field(...)` mein = "yeh zaroori hai" | Jab `Field()` use karo aur default na dena ho |
| `Optional[X]` | X **ya** `None` | Jab field na bhi ho sakti ho — **`= None` bhi likho** warna phir bhi zaroori rahegi! |
| `Union[A, B]` | A **ya** B | Jab data do qisam ka ho sakta ho |
| `List[X]` / `Dict[K, V]` | List / dictionary jis ke andar X ya K→V hon | Bohat saari cheezon ke liye |
| **Decorator** (`@...`) | Function ke upar lagi "tag" jo uska kaam badal deti hai | `@field_validator`, `@computed_field`, `@app.get` |
| `@field_validator('x')` | Ek field ka apna rule | Jab `Field()` ke rules kaafi na hon |
| `@model_validator` | Poore model ka rule | Do fields ko compare karna ho |
| `@classmethod` | Function jo object ki jagah **class** par chalta hai | `@field_validator` ke neeche lagao (acchi aadat) |
| `cls` | Class khud (`User`) | `@classmethod` ka pehla parameter |
| `self` | Yeh wala object (`user`) | Aam methods aur `mode='after'` model validator mein |
| `v` | Woh value jo check ho rahi hai | Validators mein — koi bhi naam rakh sakte ho, `v` riwayat hai |
| `mode='before'` | Pydantic ke check se pehle chalo | Kacha / ganda data saaf karna (`"$4.44"` → `4.44`) |
| `mode='after'` | Pydantic ke check ke baad chalo | Type sahi ho chuki, ab apna rule lagao |
| `raise ValueError(...)` | "Data galat hai" ka signal | Validator ke andar — Pydantic isay `ValidationError` bana deta hai |
| `@property` | Method ko field ki tarah padhna (bina `()` ke) | `@computed_field` ke saath |
| `@computed_field` | Calculate hone wala field jo `model_dump()` mein bhi aaye | Total, full name, percentage |
| `**data` | Dictionary ko khol ke keyword arguments banana | `User(**data)` |
| **Forward reference** | Type ka naam quotes mein: `'Comment'` | Jab class abhi bani na ho |
| `model_rebuild()` | Model ko dobara "samjhao" | Forward reference ke baad |
| `ConfigDict` / `model_config` | Model ki settings | `strict=True`, `extra='forbid'` (faltu fields mana) |
| **Serialization** | Model → dict / JSON | Data ko API se bahar bhejna, file mein save karna |
| **JSON Schema** | Model ki shakal ka JSON naqsha | FastAPI docs, LLM tool calling |

---

## 🧰 Zaroori methods (jo har model ke paas hoti hain)

```python
user = User(id=1, name="Ali", is_active=True)
```

| Method | Kya karti hai | Output |
|--------|---------------|--------|
| `user.model_dump()` | Model → **dict** | `{'id': 1, 'name': 'Ali', 'is_active': True}` |
| `user.model_dump_json()` | Model → **JSON text** | `'{"id":1,"name":"Ali","is_active":true}'` |
| `User.model_validate(data)` | **dict** → Model (`User(**data)` jaisa) | `User(...)` |
| `User.model_validate_json(text)` | **JSON text** → Model | `User(...)` |
| `User.model_json_schema()` | Model ka **JSON schema** | `{'properties': {...}, 'required': [...]}` |
| `user.model_copy(update={...})` | Copy banao, kuch values badal ke | Naya `User` |

> ⚠️ Purane (v1) naam: `.dict()`, `.json()`, `.parse_obj()` — v2 mein upar wale naye naam use karo.

---

## 🧩 Chhoti Magar Zaroori Baatein (files mein chhupi hui)

| Cheez | Kahan hai | Matlab |
|-------|-----------|--------|
| `from typing import List, Dict, Optional, Union` | kai files | Python ko batana ke field ke andar kis type ka data hai |
| `Model(**data)` | `first_model`, `field_example`, `nested_model` | Dictionary ko khol ke model ko dena |
| `print(user)` | `first_model`, `nested_model`, `product_model` | Model ka saaf output: `id=101 name='ahmadcode' ...` |
| `model_dump()` | `computed_property` | Model ko wapas **dictionary** bana deta hai |
| `cls` aur `v` | sab validators | `cls` = class khud, `v` = woh value jo check ho rahi hai |
| `raise ValueError(...)` | sab validators | "Ruk jao! Data galat hai" — Pydantic ise error mein badal deta hai |
| `return v` / `return values` | sab validators | Sahi value wapas karna **zaroori** hai, warna value `None` ban jayegi |
| `isinstance(v, str)` | `advance_validators` (Product) | Check karna ke value text hai ya nahi |
| `v.istitle()` | `advance_validators` (Person) | Kya pehla letter capital hai? |
| `v.lower().strip()` | `advance_validators` (User) | Chhote letters + aage peeche ki spaces hatao |
| `datetime` type | `advance_validators` (DateRange) | Date/time field — `"2026-01-01"` jaisa text bhi date ban jata hai |
| `branches: List[Address] = []` | `advance_nested_model` | Khaali list default — branches na hon to bhi chalega |
| `Optional[List['Comment']] = None` | `self_reference` | Replies ho bhi sakte hain, na bhi |
| `@property` | `computed_property` | Function ko field ki tarah use karna (`booking.total_amount`, bina `()` ke) |

### ❗ Error kaise pakdein (try/except)
Files mein error aata hai to program ruk jata hai. Usey pyaar se pakadne ka tareeqa:
```python
from pydantic import ValidationError

try:
    user = User(id='101a', name='ali', is_active=True)
except ValidationError as e:
    print(e)            # batayega kaunsa field galat hai aur kyun
    print(e.errors())   # wahi cheez list ki shakal mein (program mein use karne ke liye)
```

---

## 🚀 FastAPI ke saath Pydantic

Yahi asal wajah hai ke hum Pydantic seekh rahe hain. FastAPI mein model ko function ka parameter bana do — baqi sab FastAPI khud karta hai:

```python
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

class Item(BaseModel):
    name: str = Field(..., min_length=2)
    price: float = Field(..., gt=0)
    in_stock: bool = True

@app.post("/items")
async def create_item(item: Item):   # 👈 Pydantic model
    return item
```

FastAPI kya karta hai:
1. Request ka JSON padhta hai
2. Pydantic se check karta hai — galat ho to khud **422 error** wapas bhejta hai
3. Tumhe ek saaf `Item` object deta hai
4. `/docs` page par form khud bana deta hai jahan tum test kar sakte ho

Chalao: `uv run python -m fastapi dev class1.py` → kholo http://127.0.0.1:8000/docs

---

## 🧠 Quick Yaad Rakhne Wali Table

| Zaroorat | Kya use karo |
|----------|--------------|
| Data ka "form" banana | `BaseModel` |
| Field zaroori nahi | `Optional[...] = None` |
| Agar na diya to yeh value | `= default_value` |
| Number/length ki limit | `Field(ge=, le=, min_length=)` |
| Text ki shakal (regex) | `Field(pattern=r'...')` |
| Ek field ka apna rule | `@field_validator` |
| Do fields ko milana | `@model_validator` |
| Kacha data pehle saaf karna | `mode='before'` |
| Value khud calculate ho | `@computed_field` |
| Model ke andar model | Nested model |
| "Yeh ya woh" type | `Union[A, B]` ya `A \| B` |
| Model khud ko use kare | `'ClassName'` + `model_rebuild()` |
| Model → dictionary | `model.model_dump()` |
| Model → JSON | `model.model_dump_json()` |
| Dict / JSON → Model | `Model.model_validate()` / `model_validate_json()` |
| Koi conversion nahi chahiye | `model_config = ConfigDict(strict=True)` |

---

## ⚠️ Code Mein Kuch Galtiyan (Pydantic v2 ke hisaab se)

Yeh galtiyan dhoond ke theek karna bhi ek acchi practice hai! 🕵️ (Pydantic 2.14 par chala ke check kiya gaya.)

1. **`employee_model.py`** — chalate hi crash hoti hai:
   `PydanticUserError: regex is removed. use pattern instead`
   - `Field(regex=...)` purane v1 ka hai. v2 mein **`pattern=`** likho.
   - `regex=r''` khaali hai — asal pattern likho, jaise email ke liye `r'^\S+@\S+\.\S+$'`.
   - `examples` ek **list** honi chahiye: `examples=["Hitesh Choudhary"]`.
   - `import re` ki zaroorat nahi.
2. **`advance_validators.py`** — `Product` mein `price: str` likha hai, lekin validator use `float` bana raha hai, phir Pydantic `str` maangta hai → error. Yahan **`price: float`** hona chahiye.
3. **`advance_nested_model.py`** — `Address` class **do baar** bani hai; doosri pehli ko chhupa deti hai. Naam alag rakho (jaise `SimpleAddress`). Aur `TextConent` mein spelling galat hai → `TextContent`.
4. **`field_validation.py`** aur **`advance_validators.py`** — chalane par yeh warning aati hai:
   `PydanticDeprecatedSince212: Using @model_validator with mode='after' on a classmethod is deprecated`
   Matlab: `mode='after'` mein `cls` ki jagah **`self`** likho:
   ```python
   @model_validator(mode='after')
   def password_match(self):
       if self.password != self.confirm_password:
           raise ValueError("Password do not match")
       return self
   ```
   Aur `@field_validator` ke neeche `@classmethod` lagana acchi aadat hai:
   ```python
   @field_validator('username')
   @classmethod
   def username_length(cls, v): ...
   ```
5. **`field_example.py`**, **`advance_nested_model.py`**, **`self_reference.py`** mein `print()` nahi — chalao to kuch nahi dikhta. Galti nahi, lekin `print(...)` laga ke output dekho.
6. **`first_model.py`** aur **`product_model.py`** (`product_three`) jaan boojh ke error dete hain — yeh galti nahi, **seekhne ke liye** hai.

---

## 🏠 Homework

1. Ek `Student` model banao: `name` (kam az kam 3 letters), `roll_no` (1 se 100), `marks` (List of int).
2. `@computed_field` se `percentage` nikalo.
3. `@field_validator` lagao ke koi bhi mark 100 se zyada na ho.
4. `Student` ke andar ek nested `School` model daalo.
5. **Bonus:** `try/except ValidationError` se galat student pakdo aur error print karo.
6. **Bonus:** `Student` ko FastAPI ke `@app.post("/students")` mein use karo aur `/docs` se test karo.

**Shabash! 🎉 Ab tum Pydantic basics jaante ho!**

---

👨‍💻 Made by **[Ahmad Basit](https://ahmadbasit.com)** · 🌐 [ahmadbasit.com](https://ahmadbasit.com)
