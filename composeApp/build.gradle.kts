import org.jetbrains.kotlin.gradle.dsl.JvmTarget

plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.multiplatform")
}

kotlin {
    androidTarget { compilerOptions { jvmTarget.set(JvmTarget.JVM_17) } }
    // iPhone: derleme yalnız Mac'te (GitHub Actions macOS) yapılır
    listOf(iosArm64(), iosSimulatorArm64()).forEach {
        it.binaries.framework { baseName = "KebapKotlin"; isStatic = true }
    }
    sourceSets {
        androidMain.dependencies {
            implementation("androidx.webkit:webkit:1.12.1")
            implementation("androidx.core:core-ktx:1.15.0")
        }
    }
}

// İmza anahtarı yalnız bu bilgisayarda (depoya girmez); yoksa yayın derlemesi imzasız kalır
val sifreDosya = rootProject.file("imza/imza_sifre.txt")
val sifre = if (sifreDosya.exists()) sifreDosya.readText().trim() else ""

android {
    namespace = "com.celikgames.ustakebapci"
    compileSdk = 36
    defaultConfig {
        applicationId = "com.celikgames.ustakebapci"
        minSdk = 24
        targetSdk = 36
        versionCode = 1
        versionName = "1.0"
    }
    // Oyun dosyaları: paylasilan/oyun → APK içinde assets/oyun
    sourceSets["main"].assets.srcDirs(rootProject.file("paylasilan"))
    signingConfigs {
        create("yayin") {
            storeFile = rootProject.file("imza/imza.jks")
            storePassword = sifre
            keyAlias = "ustakebapci"
            keyPassword = sifre
        }
    }
    buildTypes {
        getByName("release") {
            if (sifre.isNotEmpty()) signingConfig = signingConfigs.getByName("yayin")
            isMinifyEnabled = false
            manifestPlaceholders["uygAd"] = "Usta Kebapçı"
        }
        getByName("debug") {
            applicationIdSuffix = ".deneme"; versionNameSuffix = "-deneme"; manifestPlaceholders["uygAd"] = "Usta Kebapçı K"
        }
    }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    lint { abortOnError = false; checkReleaseBuilds = false }
}
