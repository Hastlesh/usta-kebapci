import SwiftUI
import KebapKotlin

@main
struct UstaKebapciApp: App {
    var body: some Scene {
        WindowGroup {
            OyunEkrani()
                .ignoresSafeArea()
                .statusBarHidden(true)
                .persistentSystemOverlays(.hidden)
                .background(Color.black)
        }
    }
}

/// Kotlin'deki oyun ekranını (WKWebView) SwiftUI içine yerleştirir
struct OyunEkrani: UIViewControllerRepresentable {
    func makeUIViewController(context: Context) -> UIViewController {
        OyunEkraniKt.OyunViewController()
    }
    func updateUIViewController(_ uiViewController: UIViewController, context: Context) {}
}
