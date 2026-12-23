import android.content.Context
import android.hardware.camera2.CameraCharacteristics
import android.hardware.camera2.CameraManager

/**
 * Checks whether a device's primary cameras report Camera2 API Level 3 (HAL 3) support,
 * which is required for GCam AGC 8.4 and custom XML configs.
 */
object CheckHal3 {
    fun hasLevel3Support(context: Context): Map<String, Boolean> {
        val manager = context.getSystemService(Context.CAMERA_SERVICE) as CameraManager
        return manager.cameraIdList.associateWith { id ->
            val characteristics = manager.getCameraCharacteristics(id)
            val level = characteristics.get(CameraCharacteristics.INFO_SUPPORTED_HARDWARE_LEVEL)
            level == CameraCharacteristics.INFO_SUPPORTED_HARDWARE_LEVEL_3
        }
    }
}
