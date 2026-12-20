# История ремонта · Recovery log

[Русский](README.md) · [English](README.en.md)

Ссылки ведут на отдельные сборки. Неудачные варианты записи оставлены только в хронике.  
Links point to individual builds. Unsuccessful writers are documented only.

| Версия / Build | Что проверили и получили | Purpose and result |
|---|---|---|
| V1–V3 | Запуск собственного MIFLASH.COM и первые чтения памяти с дискеты. | Ran custom MIFLASH.COM from floppy and tested memory reads. |
| V4 | Четыре снимка E0000–FFFFF. Последние 8 КиБ совпали. | Four captures of E0000–FFFFF agreed on the last 8 KiB. |
| V5–V6 | Проверка теневой памяти и чтения внешнего ПЗУ. | Investigated shadow RAM and external ROM reads. |
| V7–V8 | Прочитали 64 КиБ, проверили LPT. | Captured 64 KiB and probed the parallel port. |
| V9 | Два чтения по 256 КиБ различались на четыре бита. | Two 256 KiB captures differed by four bits. |
| [V10](tools/V10.zip) | Получили полный дамп 512 КиБ. Исходный CRC32 D545432A. | Captured the full 512 KiB. Original CRC32 D545432A. |
| [V11](tools/V11.zip) | Проверка ID командами микросхемы без программирования. | Issued chip ID commands without programming. |
| [V11B](tools/V11B.zip) | Сравнили два прохода по областям и байт 681A7. | Compared regions and byte 681A7 across two passes. |
| V12 / [V12R](tools/V12R.zip) | После попытки ремонта сектор оказался пустым. R проверяет чтением. | The sector read back erased after a repair attempt. R checks it by reading. |
| V13 / [V13R](tools/V13R.zip) | Совпали первые 3 байта. R трижды считает совпадения и пропуски. | First 3 bytes matched. R counts matches and missing bytes three times. |
| V14 / [V14R](tools/V14R.zip) | Дошли до 10 байт. R сверяет соседние области. | Reached 10 bytes. R checks surrounding regions. |
| V15–V16 | 13, затем 26 байт. Остановки на разных адресах. | Reached 13, then 26 bytes. Stops occurred at different addresses. |
| [V17-ID](tools/V17-ID.zip) | Все 8 проверок дали 4003. Отдельная попытка записи V17 остановилась с ID 0002. | All 8 ID probes returned 4003. A separate V17 write attempt stopped with ID 0002. |
| [V18-WRITE](tools/V18-WRITE.zip) | **Автозапись.** Продолжили с 6801A, получили VERIFIED и нормальный POST. | **Automatic write.** Resumed at 6801A, reached VERIFIED and normal POST. |
| V19 / [V19R](tools/V19R.zip) | Вторая микросхема 0049. Остановка 0002. R показала меняющиеся CRC. | Second chip 0049. Stopped with code 0002. R revealed varying CRCs. |
| [V20R](tools/V20R.zip) | В десяти проходах менялись байты по адресам 05A7C, 4E3BF, 65C13. | Ten passes revealed varying bytes at 05A7C, 4E3BF and 65C13. |
