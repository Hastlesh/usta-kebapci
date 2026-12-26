import SwiftUI
import AVFAudio
import KebapKotlin

@main
struct UstaKebapciApp: App {
    init() {
        // Oyun sesi, telefonun sessiz anahtari acikken de duyulsun (ses oyun icinden kapatilir)
        try? AVAudioSession.sharedInstance().setCategory(.playback, mode: .default)
    }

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
