# Appendix F. What the cross-game check changed

Items from the first version of this document that the check against both games reclassified. Everything else that is described as unused was confirmed unused in both games.

| Asset | Ships in | Evidence | Change |
|---|---|---|---|
| 05vtiebm.3do | MotS JKMRES | Unreferenced in both games, but it is an animation export of the TIE bomber tieb.3do (same textures, same vertex count), which JK uses in 01narshadda, 06bbarons, 08escape88 and MotS in s1l1_rebelbase. | Reworded: in-game ship, unused animation file |
| 05vcrowm.3do | MotS JKMRES | Unreferenced in both games; same texture set as crow.3do, used in many JK levels and MotS mdm12_spaceport. | Reworded: in-game ship, unused animation file |
| 05vtrnwg.3do | MotS JKMRES | Unreferenced in both games; the transport with WeeGee on it (droid nodes plus T~TRANSP; TTRN and WeeGee textures). ttrn.3do and wg.3do are used in JK level 4. | Reworded: WeeGee riding the transport |
| yss.3do | MotS JKMRES | The ysalamiri is used in MotS (ys.3do in s5l2_darkswamp and KFY maps k1-k5). yss is the unreferenced shoulder export of the same model. | Moved to alternate exports |
| ligt.3do | JK Res2 | Earlier copy of the Force Lightning segment. Both games use ligt2.3do (same texture, same 30 vertices) via +force_ltpeice. | Reworded: effect is used, this copy is not |
| kysnap3.key | JK Res2 + MotS JKMRES | Unused in JK but used in MotS (s5l2_darkswamp, s5l4_lowersith, a MotS puppet). | Corrected |
| sab0.3do | JK + MotS | Used in both games. | Removed from the unused list at the time. **Superseded** by [Finding 44](e-weapons-animations-models.md#finding-44): almost every JK level lists the `+force_saber` template, but no JK script fires it. |
| bikeacl1.wav, biketrn1.wav | JK Res1hi | Played in JK level 4 by 04_soundofcars.cog. | Removed from the unused list |
| 13wcanw7.mat | MotS JKMRES | Used by MotS s1l1_rebelbase. | Removed from the contact sheet; noted |
| 13fwater.mat | MotS JKMRES | Byte-identical to the JK texture used in 04escapehouse, 06bbarons, 17asarris. | Excluded from the unused 13 count (41 of 43) |
| kbface.mat | MotS JKMRES | Used by KYkb.3do, the "Kaerrobanii" multiplayer skin in models.dat. | Removed from the contact sheet |
| 09sky01.mat | JK Res2 | Unused in JK, but the identical MotS copy is used by cutscene levels s4l3_ocs and s4l3_ecs. | Removed from the contact sheet |
| dflt.cmp | JK Res2 | JK copy unreferenced, but MotS's own dflt.cmp is loaded by cutscene s4l2_ocs. | Removed from unused colormaps |
| u2.3do, ug.3do | MotS JKMRES | Same geometry as the used u2alt.3do / ugalt.3do. | Reclassified as alternate copies |
| shutdunc.3do, kelbite.3do, walt.3do | MotS JKMRES | Copies or variants of used shut.3do, kd.3do (JK Kell dragon) and walt_b.3do. | Reclassified as alternate copies |
| kyasleep, kb, dvboss, mjsaber, s0alt, s1alt, du2alt | MotS JKMRES | Unreferenced, but alternate exports of characters that are in the game. | Grouped as alternate exports |
| 00_glass.mat | missing in JK | JK shard0.3do asks for it; JK does not ship it but MotS ships and uses it. | Missing-reference note updated |
