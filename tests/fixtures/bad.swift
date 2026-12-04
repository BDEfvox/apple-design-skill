import SwiftUI
import UIKit

struct BadView: View {
    @State private var items = [1, 2, 3]
    @State private var spin = false

    var body: some View {
        NavigationView { // expect: SW015
            VStack {
                Text("Hello")
                    .font(.system(size: 14)) // expect: SW002
                    .foregroundColor(.gray) // expect: SW003
                    .foregroundStyle(Color(red: 0.1, green: 0.2, blue: 0.3)) // expect: SW001
                    .foregroundStyle(Color(hex: "007AFF")) // expect: SW001, SW013

                Button(action: add) { // expect: SW005
                    Image(systemName: "plus")
                        .frame(width: 30, height: 30) // expect: SW004
                }

                Button { toggleMenu() } label: {
                    Image(systemName: "line.3.horizontal") // expect: SW016
                }
                .accessibilityLabel("Menu")

                Text("Tap me")
                    .onTapGesture { add() } // expect: SW012

                ForEach(items, id: \.self) { item in
                    Text("Row \(item)")
                        .glassEffect() // expect: SW009
                }

                Circle()
                    .rotationEffect(.degrees(spin ? 360 : 0))
                    .animation(.linear(duration: 2).repeatForever(autoreverses: false), value: spin) // expect: SW011
            }
            .toolbarBackground(Color.red, for: .navigationBar) // expect: SW010
            .background(Color.blue.ignoresSafeArea()) // expect: SW006
            .preferredColorScheme(.dark) // expect: SW014
        }
    }

    func layout() {
        let w = UIScreen.main.bounds.width // expect: SW007
        if UIDevice.current.userInterfaceIdiom == .pad { // expect: SW008
            print(w)
        }
        let f = UIFont.systemFont(ofSize: 15) // expect: SW002
        let u = UIColor(red: 1, green: 0, blue: 0, alpha: 1) // expect: SW001
        let l = #colorLiteral(red: 1, green: 0, blue: 0, alpha: 1) // expect: SW001
        let appearance = UINavigationBarAppearance()
        appearance.backgroundColor = .systemRed // expect: SW010
        _ = (f, u, l)
    }

    func corners(view: UIView) {
        _ = Text("a").cornerRadius(12) // expect: SW017
        _ = RoundedRectangle(cornerRadius: 12, style: .circular) // expect: SW018
        view.layer.cornerRadius = 12 // expect: SW019
        view.layer.cornerRadius = 0
    }

    func a() {}
}

struct GlassPile: View {
    var body: some View {
        VStack {
            Text("a").glassEffect()
            Text("b").glassEffect()
            Text("c").glassEffect()
            Text("d").glassEffect() // expect: SW009
            Text("e").glassEffect()
        }
    }
}
