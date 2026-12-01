import SwiftUI
import WebKit
import UIKit

private let HOME = URL(string: "https://datalibrairie.com/?source=ios")!
private let HOST = "datalibrairie.com"
private let NAVY = UIColor(red: 11/255, green: 37/255, blue: 69/255, alpha: 1)

@main
struct DataLibrairieApp: App {
    var body: some Scene { WindowGroup { ShopView().ignoresSafeArea(.container, edges: .bottom) } }
}

/// Vue principale : la boutique datalibrairie.com dans une vue web native, avec fonctions iPhone
struct ShopView: View {
    @StateObject private var model = ShopModel()
    var body: some View {
        ZStack {
            WebView(model: model)
            if model.offline { OfflineView { model.reload() } }
            if model.loading && !model.offline {
                VStack { ProgressView(value: model.progress).tint(Color(NAVY)); Spacer() }
            }
        }
    }
}

final class ShopModel: NSObject, ObservableObject {
    @Published var offline = false
    @Published var loading = true
    @Published var progress = 0.0
    weak var web: WKWebView?
    func reload() {
        offline = false
        if let w = web { if w.url == nil { w.load(URLRequest(url: HOME)) } else { w.reload() } }
    }
}

struct OfflineView: View {
    let retry: () -> Void
    private var ar: Bool { Locale.preferredLanguages.first?.hasPrefix("ar") ?? false }
    var body: some View {
        VStack(spacing: 16) {
            Image(systemName: "wifi.slash").font(.system(size: 48)).foregroundColor(Color(NAVY))
            Text(ar ? "أنت غير متصل بالإنترنت" : "Vous êtes hors ligne").font(.title2).bold()
            Text(ar ? "تحقق من اتصالك ثم أعد المحاولة." : "Vérifiez votre connexion Internet, puis réessayez.")
                .multilineTextAlignment(.center).foregroundColor(.secondary)
            Button(action: retry) { Text(ar ? "إعادة المحاولة" : "Réessayer").bold().padding(.horizontal, 28).padding(.vertical, 12) }
                .background(Color(NAVY)).foregroundColor(.white).cornerRadius(12)
        }.padding(32).frame(maxWidth: .infinity, maxHeight: .infinity).background(Color(.systemBackground))
    }
}

struct WebView: UIViewRepresentable {
    @ObservedObject var model: ShopModel

    func makeCoordinator() -> Coordinator { Coordinator(model) }

    func makeUIView(context: Context) -> WKWebView {
        let cfg = WKWebViewConfiguration()
        cfg.allowsInlineMediaPlayback = true
        cfg.applicationNameForUserAgent = "DataLibrairieiOS/1.0"
        // Pont natif : vibration quand un produit est ajouté au panier
        let js = """
        document.addEventListener('click', function (e) {
          var b = e.target.closest && e.target.closest('.js-add');
          if (b && window.webkit) window.webkit.messageHandlers.native.postMessage('cart');
        }, true);
        """
        cfg.userContentController.addUserScript(WKUserScript(source: js, injectionTime: .atDocumentEnd, forMainFrameOnly: true))
        cfg.userContentController.add(context.coordinator, name: "native")

        let w = WKWebView(frame: .zero, configuration: cfg)
        w.navigationDelegate = context.coordinator
        w.uiDelegate = context.coordinator
        w.allowsBackForwardNavigationGestures = true
        w.scrollView.contentInsetAdjustmentBehavior = .automatic
        w.isOpaque = false
        w.backgroundColor = UIColor(red: 251/255, green: 248/255, blue: 241/255, alpha: 1)
        let refresh = UIRefreshControl()
        refresh.addTarget(context.coordinator, action: #selector(Coordinator.pull(_:)), for: .valueChanged)
        w.scrollView.refreshControl = refresh
        w.addObserver(context.coordinator, forKeyPath: #keyPath(WKWebView.estimatedProgress), options: .new, context: nil)
        model.web = w
        w.load(URLRequest(url: HOME))
        return w
    }

    func updateUIView(_ uiView: WKWebView, context: Context) {}

    final class Coordinator: NSObject, WKNavigationDelegate, WKUIDelegate, WKScriptMessageHandler {
        let model: ShopModel
        init(_ m: ShopModel) { model = m }

        @objc func pull(_ sender: UIRefreshControl) { model.reload(); DispatchQueue.main.asyncAfter(deadline: .now() + 0.8) { sender.endRefreshing() } }

        override func observeValue(forKeyPath keyPath: String?, of object: Any?, change: [NSKeyValueChangeKey: Any]?, context: UnsafeMutableRawPointer?) {
            if let w = object as? WKWebView { DispatchQueue.main.async { self.model.progress = w.estimatedProgress } }
        }

        func userContentController(_ c: WKUserContentController, didReceive message: WKScriptMessage) {
            if (message.body as? String) == "cart" { UINotificationFeedbackGenerator().notificationOccurred(.success) }
        }

        // Liens : la boutique reste dans l'appli ; WhatsApp, téléphone, cartes s'ouvrent dans les applis natives
        func webView(_ w: WKWebView, decidePolicyFor action: WKNavigationAction, decisionHandler: @escaping (WKNavigationActionPolicy) -> Void) {
            guard let url = action.request.url else { return decisionHandler(.allow) }
            let scheme = url.scheme?.lowercased() ?? ""
            let host = url.host?.lowercased() ?? ""
            if scheme == "http" || scheme == "https" {
                let ours = host == HOST || host.hasSuffix("." + HOST)
                let embedded = action.targetFrame != nil && !(action.targetFrame!.isMainFrame)
                if ours || embedded { return decisionHandler(.allow) }
            }
            UIApplication.shared.open(url)
            decisionHandler(.cancel)
        }

        // Liens target="_blank"
        func webView(_ w: WKWebView, createWebViewWith c: WKWebViewConfiguration, for action: WKNavigationAction, windowFeatures: WKWindowFeatures) -> WKWebView? {
            if let url = action.request.url {
                if url.host?.lowercased().hasSuffix(HOST) == true { w.load(action.request) } else { UIApplication.shared.open(url) }
            }
            return nil
        }

        func webView(_ w: WKWebView, didStartProvisionalNavigation n: WKNavigation!) { model.loading = true }
        func webView(_ w: WKWebView, didFinish n: WKNavigation!) { model.loading = false; model.offline = false }
        func webView(_ w: WKWebView, didFailProvisionalNavigation n: WKNavigation!, withError e: Error) { fail(e) }
        func webView(_ w: WKWebView, didFail n: WKNavigation!, withError e: Error) { fail(e) }
        private func fail(_ e: Error) {
            model.loading = false
            let c = (e as NSError).code
            if c == NSURLErrorNotConnectedToInternet || c == NSURLErrorNetworkConnectionLost || c == NSURLErrorTimedOut || c == NSURLErrorCannotFindHost { model.offline = true }
        }
    }
}
