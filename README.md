VSCode dark theme inspired by [Nord](https://marketplace.visualstudio.com/items?itemName=arcticicestudio.nord-visual-studio-code) and [Nord Deep](https://marketplace.visualstudio.com/items?itemName=marlosirapuan.nord-deep).

## **VSCode**

Available on [open-vsx.org](https://open-vsx.org/extension/Yukina/yukinord).

![""](https://raw.githubusercontent.com/yukina3230/yukinord/main/assets/preview.png)

## **Helix**

Get Helix version [here](https://github.com/yukina3230/yukinord_helix).

![""](https://raw.githubusercontent.com/yukina3230/yukinord_helix/main/preview.png)

## **Zed**

Get Zed version [here](https://github.com/yukina3230/yukinord_zed).

![""](https://raw.githubusercontent.com/yukina3230/yukinord_zed/main/preview.png)

## **Xcode**

Download [`xcode/Yukinord.xccolortheme`](xcode/Yukinord.xccolortheme), then install it:

```sh
mkdir -p ~/Library/Developer/Xcode/UserData/FontAndColorThemes
cp xcode/Yukinord.xccolortheme ~/Library/Developer/Xcode/UserData/FontAndColorThemes/
```

Restart Xcode and select **Yukinord** in **Settings → Themes**.

To rebuild the theme after palette changes, run `python3 scripts/build-xcode-theme.py`. It uses the Default (Dark) theme of the Xcode selected by `xcode-select` as its base. You can also pass a base `.xccolortheme` path as an argument.
