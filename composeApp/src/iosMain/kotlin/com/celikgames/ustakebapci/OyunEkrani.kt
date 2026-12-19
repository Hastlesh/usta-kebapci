package com.celikgames.ustakebapci

import kotlinx.cinterop.ExperimentalForeignApi
import platform.CoreGraphics.CGRectMake
import platform.Foundation.NSBundle
import platform.Foundation.NSNotificationCenter
import platform.Foundation.NSOperationQueue
import platform.UIKit.UIApplicationWillResignActiveNotification
import platform.UIKit.UIColor
import platform.UIKit.UIScrollViewContentInsetAdjustmentBehavior
import platform.UIKit.UIViewController
import platform.WebKit.WKAudiovisualMediaTypeNone
import platform.WebKit.WKUserScript
import platform.WebKit.WKUserScriptInjectionTime
import platform.WebKit.WKWebView
import platform.WebKit.WKWebViewConfiguration

/**
 * iPhone oyun ekranı: uygulama paketindeki oyun/index.html tam ekran WKWebView'da açılır.
 * Kayıt (localStorage) cihazda kalır; internet kullanılmaz. SwiftUI tarafı bu denetleyiciyi gösterir.
 */
@OptIn(ExperimentalForeignApi::class)
fun OyunViewController(): UIViewController {
    val ayar = WKWebViewConfiguration()
    ayar.allowsInlineMediaPlayback = true
    // Oyun sesleri (WebAudio) dokunuşu beklemeden çalabilsin
    ayar.mediaTypesRequiringUserActionForPlayback = WKAudiovisualMediaTypeNone
    ayar.userContentController.addUserScript(
        WKUserScript(
            source = Oyun.baslangicJs("ios"),
            injectionTime = WKUserScriptInjectionTime.WKUserScriptInjectionTimeAtDocumentStart,
            forMainFrameOnly = true
        )
    )
    val web = WKWebView(frame = CGRectMake(0.0, 0.0, 0.0, 0.0), configuration = ayar)
    web.backgroundColor = UIColor.blackColor
    web.scrollView.backgroundColor = UIColor.blackColor
    web.scrollView.scrollEnabled = false
    web.scrollView.bounces = false
    web.scrollView.contentInsetAdjustmentBehavior =
        UIScrollViewContentInsetAdjustmentBehavior.UIScrollViewContentInsetAdjustmentNever

    val kok = NSBundle.mainBundle.resourceURL
    val dizin = kok?.URLByAppendingPathComponent(Oyun.KLASOR)
    val sayfa = dizin?.URLByAppendingPathComponent(Oyun.SAYFA)
    if (dizin != null && sayfa != null) web.loadFileURL(sayfa, allowingReadAccessToURL = dizin)

    // Arka plana geçerken oyunu molaya al
    NSNotificationCenter.defaultCenter.addObserverForName(
        UIApplicationWillResignActiveNotification, null, NSOperationQueue.mainQueue
    ) { _ -> web.evaluateJavaScript(Oyun.DURAKLAT_JS, null) }

    val vc = UIViewController(nibName = null, bundle = null)
    vc.view = web
    return vc
}
