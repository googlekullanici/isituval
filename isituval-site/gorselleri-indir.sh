#!/bin/bash
# Isı Tuval — Unsplash'tan ücretsiz lisanslı görselleri indirir (Unsplash License, ticari kullanım serbest)
# Kullanım: bu klasörde  bash gorselleri-indir.sh
cd "$(dirname "$0")/assets/img" || exit 1
U="https://images.unsplash.com/photo-"
get(){ echo "↓ $1"; curl -fsSL -o "$1" "$U$2?auto=format&fm=jpg&q=80&fit=crop&$3" || echo "  HATA: $1"; }
# iç mekân fotoğrafları
get hero-daire.jpg  1560184897-67f4a3f9a7fa "w=900&h=900"
get hero-oda.jpg    1606654810659-8d4282752758 "w=1400&h=900"
get ic-1.jpg        1638284457192-27d3d0ec51aa "w=1000&h=650"
get ic-2.jpg        1672927936377-97d1be3976cd "w=1000&h=650"
get banyo.jpg       1595514534785-44a24a4d9467 "w=1200&h=900"
# tablo baskı tasarımları (2:1)
get tablo-gunbatimi.jpg     1506744038136-46273834b3fb "w=1400&h=700"
get tablo-gece-deniz.jpg    1584278773680-8d940a213dcf "w=1400&h=700"
get tablo-orman.jpg         1685391722227-df9eec0583ec "w=1400&h=700"
get tablo-geometrik.jpg     1688588428105-c9cadcc670ab "w=1400&h=700"
get tablo-renk-alanlari.jpg 1581337204873-ef36aa186caa "w=1400&h=700"
get tablo-suluboya.jpg      1578301996581-bf7caec556c0 "w=1400&h=700"
echo "Tamam. Sayfayı yenileyin."
