// addInitScript para testes sem imagem: nada vai para a placa de vídeo simulada
{const P=WebGL2RenderingContext.prototype;for(const n of ['bufferData','bufferSubData','drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced','texSubImage3D','generateMipmap'])P[n]=function(){}}
